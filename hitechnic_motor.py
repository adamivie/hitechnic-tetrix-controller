"""
HiTechnic DC Motor Controller Library for TETRIX
Provides control interface for HiTechnic DC Motor Controller via I2C
"""

try:
    import smbus
except ImportError:
    import smbus2 as smbus


class HiTechnicMotor:
    """
    Interface for HiTechnic DC Motor Controller
    
    The controller manages two DC motors with the following features:
    - Power control (-100 to +100)
    - Direction control (forward/reverse)
    - Brake control
    - Encoder support for position tracking
    """
    
    # I2C Register addresses
    REG_MODE = 0x44
    REG_MOTOR1_MODE = 0x45
    REG_MOTOR1_POWER = 0x46
    REG_MOTOR2_MODE = 0x47
    REG_MOTOR2_POWER = 0x48
    
    # Encoder registers
    REG_ENCODER1_TARGET = 0x40  # 4 bytes (long)
    REG_ENCODER2_TARGET = 0x4C  # 4 bytes (long)
    REG_ENCODER1_CURRENT = 0x4C  # 4 bytes (long) - read position
    REG_ENCODER2_CURRENT = 0x50  # 4 bytes (long) - read position
    
    # Motor modes
    MODE_POWER = 0x00  # Direct power control
    MODE_BRAKE = 0x01  # Brake mode
    MODE_FLOAT = 0x00  # Float mode (coast)
    
    # Default I2C address
    DEFAULT_ADDRESS = 0x02
    
    def __init__(self, bus=1, address=DEFAULT_ADDRESS):
        """
        Initialize the motor controller
        
        Args:
            bus: I2C bus number (default: 1)
            address: I2C address of the controller (default: 0x02)
        """
        self.bus = smbus.SMBus(bus)
        self.address = address
        self._initialize()
    
    def _initialize(self):
        """Initialize the controller to default state"""
        self.stop_all()
    
    def _set_motor_power(self, motor, power):
        """
        Set motor power
        
        Args:
            motor: Motor number (1 or 2)
            power: Power level (-100 to +100)
                  Positive = forward, Negative = reverse
        """
        # Clamp power to valid range
        power = max(-100, min(100, power))
        
        # Convert to unsigned byte (0-255)
        # Controller expects: 0 = full reverse, 128 = stop, 255 = full forward
        power_byte = int((power + 100) * 255 / 200)
        
        if motor == 1:
            self.bus.write_byte_data(self.address, self.REG_MOTOR1_POWER, power_byte)
        elif motor == 2:
            self.bus.write_byte_data(self.address, self.REG_MOTOR2_POWER, power_byte)
        else:
            raise ValueError("Motor must be 1 or 2")
    
    def _set_motor_mode(self, motor, mode):
        """
        Set motor mode (power, brake, or float)
        
        Args:
            motor: Motor number (1 or 2)
            mode: Motor mode (MODE_POWER, MODE_BRAKE, MODE_FLOAT)
        """
        if motor == 1:
            self.bus.write_byte_data(self.address, self.REG_MOTOR1_MODE, mode)
        elif motor == 2:
            self.bus.write_byte_data(self.address, self.REG_MOTOR2_MODE, mode)
        else:
            raise ValueError("Motor must be 1 or 2")
    
    def set_motor1_power(self, power):
        """
        Set motor 1 power
        
        Args:
            power: Power level (-100 to +100)
        """
        self._set_motor_mode(1, self.MODE_POWER)
        self._set_motor_power(1, power)
    
    def set_motor2_power(self, power):
        """
        Set motor 2 power
        
        Args:
            power: Power level (-100 to +100)
        """
        self._set_motor_mode(2, self.MODE_POWER)
        self._set_motor_power(2, power)
    
    def set_motors(self, motor1_power, motor2_power):
        """
        Set both motors simultaneously
        
        Args:
            motor1_power: Power for motor 1 (-100 to +100)
            motor2_power: Power for motor 2 (-100 to +100)
        """
        self.set_motor1_power(motor1_power)
        self.set_motor2_power(motor2_power)
    
    def brake_motor1(self):
        """Apply brake to motor 1"""
        self._set_motor_mode(1, self.MODE_BRAKE)
        self._set_motor_power(1, 0)
    
    def brake_motor2(self):
        """Apply brake to motor 2"""
        self._set_motor_mode(2, self.MODE_BRAKE)
        self._set_motor_power(2, 0)
    
    def brake_all(self):
        """Apply brake to all motors"""
        self.brake_motor1()
        self.brake_motor2()
    
    def float_motor1(self):
        """Set motor 1 to float (coast)"""
        self._set_motor_mode(1, self.MODE_FLOAT)
        self._set_motor_power(1, 0)
    
    def float_motor2(self):
        """Set motor 2 to float (coast)"""
        self._set_motor_mode(2, self.MODE_FLOAT)
        self._set_motor_power(2, 0)
    
    def stop_all(self):
        """Stop all motors (brake)"""
        self.brake_all()
    
    def get_encoder1(self):
        """
        Read encoder 1 position
        
        Returns:
            Encoder count (32-bit signed integer)
        """
        try:
            # Read 4 bytes for encoder value
            data = self.bus.read_i2c_block_data(self.address, self.REG_ENCODER1_CURRENT, 4)
            # Convert bytes to signed 32-bit integer
            value = (data[0] << 24) | (data[1] << 16) | (data[2] << 8) | data[3]
            # Convert to signed
            if value > 0x7FFFFFFF:
                value -= 0x100000000
            return value
        except Exception as e:
            print(f"Error reading encoder 1: {e}")
            return 0
    
    def get_encoder2(self):
        """
        Read encoder 2 position
        
        Returns:
            Encoder count (32-bit signed integer)
        """
        try:
            # Read 4 bytes for encoder value
            data = self.bus.read_i2c_block_data(self.address, self.REG_ENCODER2_CURRENT, 4)
            # Convert bytes to signed 32-bit integer
            value = (data[0] << 24) | (data[1] << 16) | (data[2] << 8) | data[3]
            # Convert to signed
            if value > 0x7FFFFFFF:
                value -= 0x100000000
            return value
        except Exception as e:
            print(f"Error reading encoder 2: {e}")
            return 0
    
    def reset_encoder1(self):
        """Reset encoder 1 to zero"""
        try:
            # Write 4 bytes of zeros
            self.bus.write_i2c_block_data(self.address, self.REG_ENCODER1_TARGET, [0, 0, 0, 0])
        except Exception as e:
            print(f"Error resetting encoder 1: {e}")
    
    def reset_encoder2(self):
        """Reset encoder 2 to zero"""
        try:
            # Write 4 bytes of zeros
            self.bus.write_i2c_block_data(self.address, self.REG_ENCODER2_TARGET, [0, 0, 0, 0])
        except Exception as e:
            print(f"Error resetting encoder 2: {e}")
    
    def reset_encoders(self):
        """Reset both encoders to zero"""
        self.reset_encoder1()
        self.reset_encoder2()
    
    def close(self):
        """Clean up resources"""
        self.stop_all()
        self.bus.close()
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()
