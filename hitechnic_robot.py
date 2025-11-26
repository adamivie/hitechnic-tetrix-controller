"""
HiTechnic Robot Controller - Unified interface for motors and servos
Manages multiple motor controllers and servo controller for complete robot control
"""

from .hitechnic_motor import HiTechnicMotor
from .hitechnic_servo import HiTechnicServo


class HiTechnicRobot:
    """
    Unified controller for HiTechnic robotics system
    
    Manages:
    - 6 DC motors (3 motor controllers with 2 motors each)
    - 6 servos (1 servo controller)
    
    Motor numbering: 1-6
    Servo numbering: 1-6
    """
    
    # Default I2C addresses
    DEFAULT_MOTOR_ADDRESSES = [0x02, 0x03, 0x04]  # 3 motor controllers
    DEFAULT_SERVO_ADDRESS = 0x01  # 1 servo controller
    
    def __init__(self, bus=1, 
                 motor_addresses=None, 
                 servo_address=None,
                 enable_motors=True,
                 enable_servos=True):
        """
        Initialize the robot controller
        
        Args:
            bus: I2C bus number (default: 1)
            motor_addresses: List of 3 I2C addresses for motor controllers
            servo_address: I2C address for servo controller
            enable_motors: Enable motor controllers (default: True)
            enable_servos: Enable servo controller (default: True)
        """
        self.bus = bus
        
        # Use default addresses if not provided
        if motor_addresses is None:
            motor_addresses = self.DEFAULT_MOTOR_ADDRESSES
        if servo_address is None:
            servo_address = self.DEFAULT_SERVO_ADDRESS
        
        # Initialize motor controllers
        self.motor_controllers = []
        self.motors_enabled = enable_motors
        
        if enable_motors:
            for addr in motor_addresses:
                try:
                    controller = HiTechnicMotor(bus=bus, address=addr)
                    self.motor_controllers.append(controller)
                except Exception as e:
                    print(f"Warning: Could not initialize motor controller at 0x{addr:02X}: {e}")
                    self.motor_controllers.append(None)
        
        # Initialize servo controller
        self.servo_controller = None
        self.servos_enabled = enable_servos
        
        if enable_servos:
            try:
                self.servo_controller = HiTechnicServo(bus=bus, address=servo_address)
            except Exception as e:
                print(f"Warning: Could not initialize servo controller at 0x{servo_address:02X}: {e}")
    
    def _get_motor_controller(self, motor_num):
        """
        Get the controller and local motor number for a given motor
        
        Args:
            motor_num: Motor number (1-6)
        
        Returns:
            Tuple of (controller, local_motor_num)
        """
        if motor_num < 1 or motor_num > 6:
            raise ValueError("Motor number must be 1-6")
        
        # Determine which controller and which motor on that controller
        # Motors 1-2 -> Controller 0, Motors 3-4 -> Controller 1, Motors 5-6 -> Controller 2
        controller_index = (motor_num - 1) // 2
        local_motor = ((motor_num - 1) % 2) + 1  # 1 or 2
        
        if controller_index >= len(self.motor_controllers):
            raise ValueError(f"Motor controller {controller_index} not available")
        
        controller = self.motor_controllers[controller_index]
        if controller is None:
            raise ValueError(f"Motor controller {controller_index} is not initialized")
        
        return controller, local_motor
    
    # ========================
    # Motor Control Methods
    # ========================
    
    def set_motor(self, motor_num, power):
        """
        Set a single motor's power
        
        Args:
            motor_num: Motor number (1-6)
            power: Power level (-100 to +100)
        """
        if not self.motors_enabled:
            return
        
        controller, local_motor = self._get_motor_controller(motor_num)
        
        if local_motor == 1:
            controller.set_motor1_power(power)
        else:
            controller.set_motor2_power(power)
    
    def set_motors(self, *powers):
        """
        Set multiple motors at once
        
        Args:
            *powers: Up to 6 power values (-100 to +100)
                    Pass None to skip a motor
        
        Example:
            robot.set_motors(50, 60, 70, 80, 90, 100)  # Set all 6 motors
            robot.set_motors(50, 60)  # Set only motors 1 and 2
            robot.set_motors(50, None, 70)  # Set motors 1 and 3, skip motor 2
        """
        if not self.motors_enabled:
            return
        
        for i, power in enumerate(powers):
            if power is not None:
                self.set_motor(i + 1, power)
    
    def set_all_motors(self, power):
        """
        Set all motors to the same power
        
        Args:
            power: Power level (-100 to +100)
        """
        if not self.motors_enabled:
            return
        
        for i in range(1, 7):
            try:
                self.set_motor(i, power)
            except Exception:
                pass  # Skip motors that aren't available
    
    def brake_motor(self, motor_num):
        """
        Brake a specific motor
        
        Args:
            motor_num: Motor number (1-6)
        """
        if not self.motors_enabled:
            return
        
        controller, local_motor = self._get_motor_controller(motor_num)
        
        if local_motor == 1:
            controller.brake_motor1()
        else:
            controller.brake_motor2()
    
    def brake_all_motors(self):
        """Brake all motors"""
        if not self.motors_enabled:
            return
        
        for controller in self.motor_controllers:
            if controller is not None:
                controller.brake_all()
    
    def stop_all_motors(self):
        """Stop all motors (alias for brake_all_motors)"""
        self.brake_all_motors()
    
    def get_motor_encoder(self, motor_num):
        """
        Get encoder reading for a specific motor
        
        Args:
            motor_num: Motor number (1-6)
        
        Returns:
            Encoder count (32-bit signed integer)
        """
        if not self.motors_enabled:
            return 0
        
        controller, local_motor = self._get_motor_controller(motor_num)
        
        if local_motor == 1:
            return controller.get_encoder1()
        else:
            return controller.get_encoder2()
    
    def reset_motor_encoder(self, motor_num):
        """
        Reset encoder for a specific motor
        
        Args:
            motor_num: Motor number (1-6)
        """
        if not self.motors_enabled:
            return
        
        controller, local_motor = self._get_motor_controller(motor_num)
        
        if local_motor == 1:
            controller.reset_encoder1()
        else:
            controller.reset_encoder2()
    
    def reset_all_encoders(self):
        """Reset all motor encoders"""
        if not self.motors_enabled:
            return
        
        for controller in self.motor_controllers:
            if controller is not None:
                controller.reset_encoders()
    
    def get_all_encoders(self):
        """
        Get all encoder readings
        
        Returns:
            List of 6 encoder values
        """
        encoders = []
        for i in range(1, 7):
            try:
                encoders.append(self.get_motor_encoder(i))
            except Exception:
                encoders.append(0)
        return encoders
    
    # ========================
    # Servo Control Methods
    # ========================
    
    def set_servo(self, servo_num, position):
        """
        Set a servo position
        
        Args:
            servo_num: Servo number (1-6)
            position: Position value (0-255)
        """
        if not self.servos_enabled or self.servo_controller is None:
            return
        
        self.servo_controller.set_servo_position(servo_num, position)
    
    def set_servo_angle(self, servo_num, angle):
        """
        Set a servo position by angle
        
        Args:
            servo_num: Servo number (1-6)
            angle: Angle in degrees (0-180)
        """
        if not self.servos_enabled or self.servo_controller is None:
            return
        
        self.servo_controller.set_servo_angle(servo_num, angle)
    
    def set_servos(self, *positions):
        """
        Set multiple servos at once
        
        Args:
            *positions: Up to 6 position values (0-255)
                       Pass None to skip a servo
        
        Example:
            robot.set_servos(100, 127, 200)  # Set servos 1, 2, 3
            robot.set_servos(100, None, 200)  # Set servos 1 and 3, skip 2
        """
        if not self.servos_enabled or self.servo_controller is None:
            return
        
        for i, position in enumerate(positions):
            if position is not None:
                self.set_servo(i + 1, position)
    
    def set_all_servos(self, position):
        """
        Set all servos to the same position
        
        Args:
            position: Position value (0-255)
        """
        if not self.servos_enabled or self.servo_controller is None:
            return
        
        for i in range(1, 7):
            self.set_servo(i, position)
    
    def center_servo(self, servo_num):
        """
        Center a specific servo
        
        Args:
            servo_num: Servo number (1-6)
        """
        if not self.servos_enabled or self.servo_controller is None:
            return
        
        self.servo_controller.center_servo(servo_num)
    
    def center_all_servos(self):
        """Center all servos"""
        if not self.servos_enabled or self.servo_controller is None:
            return
        
        self.servo_controller.center_all_servos()
    
    def set_servo_step_time(self, step_time):
        """
        Set servo movement smoothing time
        
        Args:
            step_time: Time in milliseconds (0-15)
        """
        if not self.servos_enabled or self.servo_controller is None:
            return
        
        self.servo_controller.set_step_time(step_time)
    
    # ========================
    # Convenience Methods
    # ========================
    
    def tank_drive(self, left_power, right_power):
        """
        Tank drive control (assuming motors 1-3 are left, 4-6 are right)
        
        Args:
            left_power: Power for left side motors (-100 to +100)
            right_power: Power for right side motors (-100 to +100)
        """
        # Set left side (motors 1, 2, 3)
        self.set_motor(1, left_power)
        self.set_motor(2, left_power)
        self.set_motor(3, left_power)
        
        # Set right side (motors 4, 5, 6)
        self.set_motor(4, right_power)
        self.set_motor(5, right_power)
        self.set_motor(6, right_power)
    
    def arcade_drive(self, forward_power, turn_power):
        """
        Arcade drive control (single stick + turn)
        
        Args:
            forward_power: Forward/backward power (-100 to +100)
            turn_power: Turning power (-100 to +100, negative = left)
        """
        # Calculate left and right powers
        left_power = forward_power + turn_power
        right_power = forward_power - turn_power
        
        # Clamp to valid range
        left_power = max(-100, min(100, left_power))
        right_power = max(-100, min(100, right_power))
        
        self.tank_drive(left_power, right_power)
    
    def stop_all(self):
        """Stop all motors and center all servos"""
        self.brake_all_motors()
        self.center_all_servos()
    
    def emergency_stop(self):
        """Emergency stop - brake all motors immediately"""
        self.brake_all_motors()
    
    # ========================
    # Cleanup
    # ========================
    
    def close(self):
        """Clean up resources"""
        self.stop_all()
        
        # Close motor controllers
        for controller in self.motor_controllers:
            if controller is not None:
                controller.close()
        
        # Close servo controller
        if self.servo_controller is not None:
            self.servo_controller.close()
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()
