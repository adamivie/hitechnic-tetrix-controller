"""
HiTechnic Servo Controller Library for TETRIX
Provides control interface for HiTechnic Servo Controller via I2C
"""

try:
    import smbus
except ImportError:
    import smbus2 as smbus


class HiTechnicServo:
    """
    Interface for HiTechnic Servo Controller
    
    The controller manages up to 6 servo motors with the following features:
    - Position control (0-255 or angle in degrees)
    - PWM control for precise servo positioning
    - Individual servo enable/disable
    """
    
    # I2C Register addresses
    REG_STATUS = 0x40
    REG_STEPTIME = 0x41
    REG_SERVO1_POS = 0x42
    REG_SERVO2_POS = 0x43
    REG_SERVO3_POS = 0x44
    REG_SERVO4_POS = 0x45
    REG_SERVO5_POS = 0x46
    REG_SERVO6_POS = 0x47
    
    # PWM Enable register
    REG_PWM_ENABLE = 0x48
    
    # Status bits
    STATUS_SERVO1_RUNNING = 0x01
    STATUS_SERVO2_RUNNING = 0x02
    STATUS_SERVO3_RUNNING = 0x04
    STATUS_SERVO4_RUNNING = 0x08
    STATUS_SERVO5_RUNNING = 0x10
    STATUS_SERVO6_RUNNING = 0x20
    
    # Default I2C address
    DEFAULT_ADDRESS = 0x01
    
    # Servo limits (can be calibrated per servo)
    MIN_POSITION = 0
    MAX_POSITION = 255
    
    def __init__(self, bus=1, address=DEFAULT_ADDRESS):
        """
        Initialize the servo controller
        
        Args:
            bus: I2C bus number (default: 1)
            address: I2C address of the controller (default: 0x01)
        """
        self.bus = smbus.SMBus(bus)
        self.address = address
        self.servo_registers = [
            self.REG_SERVO1_POS,
            self.REG_SERVO2_POS,
            self.REG_SERVO3_POS,
            self.REG_SERVO4_POS,
            self.REG_SERVO5_POS,
            self.REG_SERVO6_POS
        ]
        self._initialize()
    
    def _initialize(self):
        """Initialize the controller to default state"""
        # Set step time to 0 for immediate response
        self.set_step_time(0)
        # Enable all servos
        self.enable_all_servos()
    
    def set_step_time(self, step_time):
        """
        Set the step time for servo movements (smoothing)
        
        Args:
            step_time: Time in milliseconds (0 = immediate, 1-15 = gradual)
        """
        step_time = max(0, min(15, step_time))
        self.bus.write_byte_data(self.address, self.REG_STEPTIME, step_time)
    
    def set_servo_position(self, servo_num, position):
        """
        Set servo position by servo number (1-6)
        
        Args:
            servo_num: Servo number (1-6)
            position: Position value (0-255)
        """
        if servo_num < 1 or servo_num > 6:
            raise ValueError("Servo number must be 1-6")
        
        # Clamp position to valid range
        position = max(self.MIN_POSITION, min(self.MAX_POSITION, position))
        
        # Set position
        reg = self.servo_registers[servo_num - 1]
        self.bus.write_byte_data(self.address, reg, position)
    
    def set_servo_angle(self, servo_num, angle):
        """
        Set servo position by angle in degrees
        
        Args:
            servo_num: Servo number (1-6)
            angle: Angle in degrees (0-180, typical servo range)
        """
        # Convert angle to position (assuming 0-180 degree range)
        # Standard servo: 0° = position 0, 180° = position 255
        angle = max(0, min(180, angle))
        position = int((angle / 180.0) * 255)
        self.set_servo_position(servo_num, position)
    
    def set_servo1(self, position):
        """Set servo 1 position (0-255)"""
        self.set_servo_position(1, position)
    
    def set_servo2(self, position):
        """Set servo 2 position (0-255)"""
        self.set_servo_position(2, position)
    
    def set_servo3(self, position):
        """Set servo 3 position (0-255)"""
        self.set_servo_position(3, position)
    
    def set_servo4(self, position):
        """Set servo 4 position (0-255)"""
        self.set_servo_position(4, position)
    
    def set_servo5(self, position):
        """Set servo 5 position (0-255)"""
        self.set_servo_position(5, position)
    
    def set_servo6(self, position):
        """Set servo 6 position (0-255)"""
        self.set_servo_position(6, position)
    
    def set_all_servos(self, positions):
        """
        Set all servo positions at once
        
        Args:
            positions: List of 6 position values (0-255)
        """
        if len(positions) != 6:
            raise ValueError("Must provide exactly 6 position values")
        
        for i, position in enumerate(positions):
            self.set_servo_position(i + 1, position)
    
    def center_servo(self, servo_num):
        """
        Center a servo (position 127)
        
        Args:
            servo_num: Servo number (1-6)
        """
        self.set_servo_position(servo_num, 127)
    
    def center_all_servos(self):
        """Center all servos (position 127)"""
        for i in range(1, 7):
            self.center_servo(i)
    
    def enable_servo(self, servo_num):
        """
        Enable PWM for a specific servo
        
        Args:
            servo_num: Servo number (1-6)
        """
        if servo_num < 1 or servo_num > 6:
            raise ValueError("Servo number must be 1-6")
        
        # Read current enable state
        current = self.bus.read_byte_data(self.address, self.REG_PWM_ENABLE)
        # Set the bit for this servo
        new_value = current | (1 << (servo_num - 1))
        self.bus.write_byte_data(self.address, self.REG_PWM_ENABLE, new_value)
    
    def disable_servo(self, servo_num):
        """
        Disable PWM for a specific servo
        
        Args:
            servo_num: Servo number (1-6)
        """
        if servo_num < 1 or servo_num > 6:
            raise ValueError("Servo number must be 1-6")
        
        # Read current enable state
        current = self.bus.read_byte_data(self.address, self.REG_PWM_ENABLE)
        # Clear the bit for this servo
        new_value = current & ~(1 << (servo_num - 1))
        self.bus.write_byte_data(self.address, self.REG_PWM_ENABLE, new_value)
    
    def enable_all_servos(self):
        """Enable PWM for all servos"""
        self.bus.write_byte_data(self.address, self.REG_PWM_ENABLE, 0x3F)  # 0b00111111
    
    def disable_all_servos(self):
        """Disable PWM for all servos"""
        self.bus.write_byte_data(self.address, self.REG_PWM_ENABLE, 0x00)
    
    def get_status(self):
        """
        Get controller status
        
        Returns:
            Status byte indicating which servos are currently moving
        """
        return self.bus.read_byte_data(self.address, self.REG_STATUS)
    
    def is_servo_moving(self, servo_num):
        """
        Check if a servo is currently moving
        
        Args:
            servo_num: Servo number (1-6)
        
        Returns:
            True if servo is moving, False otherwise
        """
        if servo_num < 1 or servo_num > 6:
            raise ValueError("Servo number must be 1-6")
        
        status = self.get_status()
        return bool(status & (1 << (servo_num - 1)))
    
    def wait_for_servo(self, servo_num, timeout=5.0):
        """
        Wait for a servo to finish moving
        
        Args:
            servo_num: Servo number (1-6)
            timeout: Maximum time to wait in seconds
        
        Returns:
            True if servo stopped, False if timeout
        """
        import time
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            if not self.is_servo_moving(servo_num):
                return True
            time.sleep(0.01)
        
        return False
    
    def close(self):
        """Clean up resources"""
        self.bus.close()
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()
