"""
ArduPilot MAVLink Bridge for HiTechnic Controllers

This module acts as a bridge between ArduPilot (Rover) and HiTechnic motor/servo controllers.
It receives MAVLink RC_CHANNELS_OVERRIDE and SERVO_OUTPUT_RAW messages and translates them
to HiTechnic controller commands.

Requirements:
    pip install pymavlink

Usage:
    python ardupilot_bridge.py --config ardupilot_config.yaml
"""

import sys
import time
import json
import argparse
from threading import Thread, Event, Lock
import logging

try:
    from pymavlink import mavutil
except ImportError:
    print("Error: pymavlink not installed. Install with: pip install pymavlink")
    sys.exit(1)

from hitechnic_robot import HiTechnicRobot


class ArduPilotBridge:
    """
    Bridge between ArduPilot and HiTechnic Controllers
    
    Receives MAVLink messages and controls motors/servos accordingly.
    """
    
    # PWM ranges
    PWM_MIN = 1000
    PWM_CENTER = 1500
    PWM_MAX = 2000
    
    # Default channel mapping
    DEFAULT_MOTOR_CHANNELS = [1, 3]  # Throttle and Steering
    DEFAULT_SERVO_CHANNELS = [5, 6, 7, 8, 9, 10]  # Additional servos
    
    def __init__(self, connection_string='udpin:0.0.0.0:14550',
                 motor_addresses=None,
                 servo_address=None,
                 config=None):
        """
        Initialize ArduPilot bridge
        
        Args:
            connection_string: MAVLink connection string
            motor_addresses: List of motor controller I2C addresses
            servo_address: Servo controller I2C address
            config: Configuration dictionary
        """
        # Setup logging
        self.logger = logging.getLogger('ArduPilotBridge')
        self.logger.setLevel(logging.INFO)
        
        # Load configuration
        self.config = config or {}
        self.connection_string = connection_string
        
        # Channel mappings
        self.motor_mapping = self.config.get('motor_mapping', {
            'mode': 'tank',  # 'tank', 'skid', or 'direct'
            'left_motors': [1, 2, 3],  # Motors for left side
            'right_motors': [4, 5, 6],  # Motors for right side
            'throttle_channel': 1,  # RC channel for throttle
            'steering_channel': 3,  # RC channel for steering
            'reverse': False,  # Reverse direction
        })
        
        self.servo_mapping = self.config.get('servo_mapping', {
            1: {'channel': 5, 'servo': 1},
            2: {'channel': 6, 'servo': 2},
            3: {'channel': 7, 'servo': 3},
            4: {'channel': 8, 'servo': 4},
            5: {'channel': 9, 'servo': 5},
            6: {'channel': 10, 'servo': 6},
        })
        
        # Initialize hardware
        self.robot = HiTechnicRobot(
            motor_addresses=motor_addresses,
            servo_address=servo_address
        )
        
        # MAVLink connection
        self.mav = None
        self.running = Event()
        self.lock = Lock()
        
        # RC channel values (1000-2000)
        self.rc_channels = [1500] * 18
        
        # Telemetry
        self.last_encoder_send = time.time()
        self.encoder_send_interval = 0.1  # 10Hz
        
        self.logger.info("ArduPilot Bridge initialized")
    
    def connect(self):
        """Connect to ArduPilot via MAVLink"""
        self.logger.info(f"Connecting to ArduPilot at {self.connection_string}")
        
        try:
            self.mav = mavutil.mavlink_connection(self.connection_string)
            
            # Wait for heartbeat
            self.logger.info("Waiting for heartbeat...")
            self.mav.wait_heartbeat()
            self.logger.info(f"Connected to system {self.mav.target_system}, component {self.mav.target_component}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Connection failed: {e}")
            return False
    
    def pwm_to_motor_power(self, pwm_value):
        """
        Convert PWM value (1000-2000) to motor power (-100 to 100)
        
        Args:
            pwm_value: PWM value from RC channel
        
        Returns:
            Motor power (-100 to 100)
        """
        if pwm_value < self.PWM_MIN:
            pwm_value = self.PWM_MIN
        if pwm_value > self.PWM_MAX:
            pwm_value = self.PWM_MAX
        
        # Convert to -100 to +100 range
        power = ((pwm_value - self.PWM_CENTER) / 500.0) * 100.0
        return int(max(-100, min(100, power)))
    
    def pwm_to_servo_position(self, pwm_value):
        """
        Convert PWM value (1000-2000) to servo position (0-255)
        
        Args:
            pwm_value: PWM value from RC channel
        
        Returns:
            Servo position (0-255)
        """
        if pwm_value < self.PWM_MIN:
            pwm_value = self.PWM_MIN
        if pwm_value > self.PWM_MAX:
            pwm_value = self.PWM_MAX
        
        # Convert to 0-255 range
        position = ((pwm_value - self.PWM_MIN) / 1000.0) * 255.0
        return int(max(0, min(255, position)))
    
    def update_motors_tank_mode(self):
        """Update motors using tank/skid steering mode"""
        throttle_ch = self.motor_mapping['throttle_channel'] - 1
        steering_ch = self.motor_mapping['steering_channel'] - 1
        
        throttle_pwm = self.rc_channels[throttle_ch]
        steering_pwm = self.rc_channels[steering_ch]
        
        # Convert to power values
        throttle = self.pwm_to_motor_power(throttle_pwm)
        steering = self.pwm_to_motor_power(steering_pwm)
        
        # Calculate left and right power
        left_power = throttle + steering
        right_power = throttle - steering
        
        # Clamp values
        left_power = max(-100, min(100, left_power))
        right_power = max(-100, min(100, right_power))
        
        # Apply reverse if configured
        if self.motor_mapping.get('reverse', False):
            left_power = -left_power
            right_power = -right_power
        
        # Set motors
        with self.lock:
            try:
                for motor in self.motor_mapping['left_motors']:
                    self.robot.set_motor(motor, left_power)
                
                for motor in self.motor_mapping['right_motors']:
                    self.robot.set_motor(motor, right_power)
                    
            except Exception as e:
                self.logger.error(f"Error updating motors: {e}")
    
    def update_motors_direct_mode(self):
        """Update motors using direct channel mapping"""
        direct_map = self.motor_mapping.get('direct_channels', {})
        
        with self.lock:
            try:
                for motor_num, channel in direct_map.items():
                    pwm = self.rc_channels[channel - 1]
                    power = self.pwm_to_motor_power(pwm)
                    self.robot.set_motor(motor_num, power)
                    
            except Exception as e:
                self.logger.error(f"Error updating motors: {e}")
    
    def update_servos(self):
        """Update servos based on RC channels"""
        with self.lock:
            try:
                for _, mapping in self.servo_mapping.items():
                    channel = mapping['channel'] - 1
                    servo_num = mapping['servo']
                    
                    pwm = self.rc_channels[channel]
                    position = self.pwm_to_servo_position(pwm)
                    
                    self.robot.set_servo(servo_num, position)
                    
            except Exception as e:
                self.logger.error(f"Error updating servos: {e}")
    
    def handle_rc_channels(self, msg):
        """Handle RC_CHANNELS_OVERRIDE or RC_CHANNELS_RAW message"""
        # Update stored channel values
        for i in range(18):
            chan_attr = f'chan{i+1}_raw'
            if hasattr(msg, chan_attr):
                value = getattr(msg, chan_attr)
                if value != 0:  # 0 means no change
                    self.rc_channels[i] = value
        
        # Update hardware based on mode
        mode = self.motor_mapping.get('mode', 'tank')
        
        if mode in ['tank', 'skid']:
            self.update_motors_tank_mode()
        elif mode == 'direct':
            self.update_motors_direct_mode()
        
        # Always update servos
        self.update_servos()
    
    def send_encoder_telemetry(self):
        """Send encoder values as telemetry to ArduPilot"""
        try:
            encoders = self.robot.get_all_encoders()
            
            # Send as custom telemetry or named values
            # You can customize this based on ArduPilot telemetry requirements
            for i, enc_value in enumerate(encoders):
                # Send as NAMED_VALUE_INT message
                self.mav.mav.named_value_int_send(
                    int(time.time() * 1000),  # time_boot_ms
                    f'ENC{i+1}'.encode('utf-8'),  # name (max 10 chars)
                    enc_value  # value
                )
                
        except Exception as e:
            self.logger.error(f"Error sending telemetry: {e}")
    
    def send_heartbeat(self):
        """Send heartbeat to ArduPilot"""
        try:
            self.mav.mav.heartbeat_send(
                mavutil.mavlink.MAV_TYPE_ONBOARD_CONTROLLER,
                mavutil.mavlink.MAV_AUTOPILOT_INVALID,
                0, 0, 0
            )
        except Exception as e:
            self.logger.error(f"Error sending heartbeat: {e}")
    
    def process_messages(self):
        """Process incoming MAVLink messages"""
        last_heartbeat = time.time()
        
        while self.running.is_set():
            try:
                # Send heartbeat every second
                if time.time() - last_heartbeat > 1.0:
                    self.send_heartbeat()
                    last_heartbeat = time.time()
                
                # Send encoder telemetry
                if time.time() - self.last_encoder_send > self.encoder_send_interval:
                    self.send_encoder_telemetry()
                    self.last_encoder_send = time.time()
                
                # Receive messages
                msg = self.mav.recv_match(blocking=False, timeout=0.01)
                
                if msg is None:
                    time.sleep(0.001)
                    continue
                
                msg_type = msg.get_type()
                
                if msg_type == 'RC_CHANNELS_OVERRIDE':
                    self.handle_rc_channels(msg)
                    
                elif msg_type == 'RC_CHANNELS_RAW' or msg_type == 'RC_CHANNELS':
                    self.handle_rc_channels(msg)
                
                elif msg_type == 'COMMAND_LONG':
                    # Handle commands if needed
                    pass
                    
            except Exception as e:
                self.logger.error(f"Error processing message: {e}")
                time.sleep(0.1)
    
    def run(self):
        """Run the bridge"""
        if not self.connect():
            self.logger.error("Failed to connect to ArduPilot")
            return False
        
        self.running.set()
        
        # Start message processing thread
        msg_thread = Thread(target=self.process_messages)
        msg_thread.daemon = True
        msg_thread.start()
        
        self.logger.info("Bridge running. Press Ctrl+C to stop.")
        
        try:
            while self.running.is_set():
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            self.logger.info("Stopping bridge...")
            self.stop()
        
        return True
    
    def stop(self):
        """Stop the bridge"""
        self.running.clear()
        
        with self.lock:
            self.robot.stop_all()
            self.robot.close()
        
        if self.mav:
            self.mav.close()
        
        self.logger.info("Bridge stopped")


def load_config(config_file):
    """Load configuration from JSON or YAML file"""
    import os
    
    if not os.path.exists(config_file):
        return None
    
    with open(config_file, 'r') as f:
        if config_file.endswith('.json'):
            return json.load(f)
        elif config_file.endswith('.yaml') or config_file.endswith('.yml'):
            try:
                import yaml
                return yaml.safe_load(f)
            except ImportError:
                print("Warning: PyYAML not installed. Install with: pip install pyyaml")
                return None
    
    return None


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='ArduPilot to HiTechnic Bridge')
    
    parser.add_argument('--connection', '-c', 
                       default='udpin:0.0.0.0:14550',
                       help='MAVLink connection string (default: udpin:0.0.0.0:14550)')
    
    parser.add_argument('--config', '-f',
                       default='ardupilot_config.json',
                       help='Configuration file (JSON or YAML)')
    
    parser.add_argument('--verbose', '-v',
                       action='store_true',
                       help='Enable verbose logging')
    
    args = parser.parse_args()
    
    # Setup logging
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Load configuration
    config = load_config(args.config)
    if config:
        print(f"Loaded configuration from {args.config}")
    else:
        print("Using default configuration")
        config = {}
    
    # Create and run bridge
    bridge = ArduPilotBridge(
        connection_string=args.connection,
        config=config
    )
    
    bridge.run()


if __name__ == '__main__':
    main()
