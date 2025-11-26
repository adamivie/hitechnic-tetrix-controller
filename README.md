# HiTechnic DC Motor & Servo Controller Library for TETRIX

A comprehensive Python library for controlling HiTechnic motor and servo controllers used with TETRIX robotics components via I2C communication.

## Features

- **6 DC Motors**: Control up to 6 DC motors using 3 motor controllers
- **6 Servos**: Control up to 6 servo motors using 1 servo controller
- Variable power control for motors (-100% to +100%)
- Precise servo positioning (0-255 or 0-180°)
- Multiple stopping modes (brake, float/coast)
- Encoder support for position tracking on all motors
- Unified robot controller for simplified control
- Tank drive and arcade drive functions
- Context manager support for safe resource handling

## Hardware Requirements

- 3× HiTechnic DC Motor Controllers (2 motors each = 6 total motors)
- 1× HiTechnic Servo Controller (6 servos)
- Raspberry Pi or similar device with I2C support
- TETRIX DC motors and servos
- Proper power supply for motors and servos

## I2C Address Configuration

Default addresses:
- **Motor Controller 1**: 0x02 (Motors 1-2)
- **Motor Controller 2**: 0x03 (Motors 3-4)
- **Motor Controller 3**: 0x04 (Motors 5-6)
- **Servo Controller**: 0x01 (Servos 1-6)

You can configure different addresses if needed.

## Installation

### 1. Enable I2C on Raspberry Pi

```bash
sudo raspi-config
# Navigate to: Interface Options -> I2C -> Enable
```

### 2. Install Required System Packages

```bash
sudo apt-get update
sudo apt-get install -y python3-pip python3-dev i2c-tools
```

### 3. Install Python Dependencies

```bash
pip3 install smbus2
```

### 4. Install the Library

Clone or download this repository:

```bash
cd /path/to/hitechnic
```

Or install directly:

```bash
pip3 install .
```

### 5. Verify I2C Connection

Check that your motor controller is detected:

```bash
sudo i2cdetect -y 1
```

You should see the device at address 0x02 (default).

## Quick Start

### Simple Robot Control (6 Motors + 6 Servos)

```python
from hitechnic_robot import HiTechnicRobot
import time

# Initialize the complete robot
robot = HiTechnicRobot()

# Control motors
robot.set_motor(1, 75)  # Motor 1 at 75%
robot.set_motors(50, 60, 70, 80, 90, 100)  # Set all 6 motors

# Tank drive
robot.tank_drive(60, 60)  # Forward
robot.tank_drive(30, 70)  # Turn left

# Control servos
robot.set_servo(1, 127)  # Servo 1 to position 127
robot.set_servo_angle(2, 90)  # Servo 2 to 90 degrees
robot.center_all_servos()  # Center all servos

# Stop everything
robot.stop_all()
robot.close()
```

### Individual Motor Control

```python
from hitechnic_motor import HiTechnicMotor
import time

# Initialize a single motor controller (controls 2 motors)
motor = HiTechnicMotor(bus=1, address=0x02)

# Run motor 1 forward at 50% power
motor.set_motor1_power(50)
time.sleep(2)

# Stop motor 1
motor.brake_motor1()

# Run both motors
motor.set_motors(60, 80)  # Motor 1: 60%, Motor 2: 80%
time.sleep(3)

motor.stop_all()
motor.close()
```

### Servo Control

```python
from hitechnic_servo import HiTechnicServo
import time

# Initialize servo controller
servo = HiTechnicServo(bus=1, address=0x01)

# Set servo by position (0-255)
servo.set_servo_position(1, 127)

# Set servo by angle (0-180 degrees)
servo.set_servo_angle(2, 90)

# Center all servos
servo.center_all_servos()

# Smooth movement
servo.set_step_time(10)  # Add smoothing
servo.set_servo_position(3, 200)

servo.close()
```

### Using Context Manager (Recommended)

```python
from hitechnic_robot import HiTechnicRobot
import time

with HiTechnicRobot() as robot:
    robot.set_all_motors(75)
    robot.center_all_servos()
    time.sleep(2)
    # Everything automatically stopped when exiting context
```

### Reading Encoders

```python
from hitechnic_robot import HiTechnicRobot
import time

with HiTechnicRobot() as robot:
    # Reset all encoders
    robot.reset_all_encoders()
    
    # Run motors
    robot.set_all_motors(50)
    
    # Read encoder values for all motors
    for i in range(10):
        encoders = robot.get_all_encoders()
        print(f"Encoders: {encoders}")
        time.sleep(0.5)
    
    robot.brake_all_motors()
```

## API Reference

### HiTechnicRobot (Unified Controller)

#### Initialization

```python
HiTechnicRobot(bus=1, motor_addresses=[0x02, 0x03, 0x04], 
               servo_address=0x01, enable_motors=True, enable_servos=True)
```

**Parameters:**
- `bus` (int): I2C bus number (default: 1)
- `motor_addresses` (list): List of 3 I2C addresses for motor controllers
- `servo_address` (int): I2C address for servo controller
- `enable_motors` (bool): Enable motor controllers
- `enable_servos` (bool): Enable servo controller

#### Motor Control Methods

**`set_motor(motor_num, power)`**  
Set a single motor's power (motor_num: 1-6, power: -100 to +100)

**`set_motors(*powers)`**  
Set multiple motors at once
```python
robot.set_motors(30, 40, 50, 60, 70, 80)  # All 6 motors
robot.set_motors(50, 60)  # Just motors 1 and 2
robot.set_motors(50, None, 70)  # Motors 1 and 3, skip motor 2
```

**`set_all_motors(power)`**  
Set all motors to the same power

**`brake_motor(motor_num)`**  
Brake a specific motor (1-6)

**`brake_all_motors()`**  
Brake all motors

**`stop_all_motors()`**  
Stop all motors (alias for brake_all_motors)

#### Encoder Methods

**`get_motor_encoder(motor_num)`**  
Get encoder reading for a specific motor (1-6)

**`get_all_encoders()`**  
Get all 6 encoder readings as a list

**`reset_motor_encoder(motor_num)`**  
Reset encoder for a specific motor

**`reset_all_encoders()`**  
Reset all motor encoders

#### Servo Control Methods

**`set_servo(servo_num, position)`**  
Set servo position (servo_num: 1-6, position: 0-255)

**`set_servo_angle(servo_num, angle)`**  
Set servo by angle (servo_num: 1-6, angle: 0-180 degrees)

**`set_servos(*positions)`**  
Set multiple servos at once
```python
robot.set_servos(100, 127, 200)  # Servos 1, 2, 3
robot.set_servos(100, None, 200)  # Servos 1 and 3, skip 2
```

**`set_all_servos(position)`**  
Set all servos to the same position

**`center_servo(servo_num)`**  
Center a specific servo (position 127)

**`center_all_servos()`**  
Center all servos

**`set_servo_step_time(step_time)`**  
Set servo movement smoothing (0-15 milliseconds)

#### Drive Control Methods

**`tank_drive(left_power, right_power)`**  
Tank drive control. Assumes motors 1-3 are left, 4-6 are right.

**`arcade_drive(forward_power, turn_power)`**  
Arcade drive control. Single stick + turn.

#### Utility Methods

**`stop_all()`**  
Stop all motors and center all servos

**`emergency_stop()`**  
Emergency brake all motors immediately

**`close()`**  
Clean up and release resources

---

### HiTechnicMotor (Individual Motor Controller)

Controls 2 DC motors on a single controller.

Controls 2 DC motors on a single controller.

```python
HiTechnicMotor(bus=1, address=0x02)
```

#### Motor Control Methods

#### `set_motor1_power(power)`
Set motor 1 power level.
- **power** (int): -100 to +100 (negative = reverse, positive = forward)

#### `set_motor2_power(power)`
Set motor 2 power level.
- **power** (int): -100 to +100

#### `set_motors(motor1_power, motor2_power)`
Set both motors simultaneously.
- **motor1_power** (int): Power for motor 1 (-100 to +100)
- **motor2_power** (int): Power for motor 2 (-100 to +100)

#### Stopping Methods

#### `brake_motor1()`
Apply brake to motor 1 (active stop).

#### `brake_motor2()`
Apply brake to motor 2 (active stop).

#### `brake_all()`
Apply brake to all motors.

#### `float_motor1()`
Set motor 1 to float/coast (passive stop).

#### `float_motor2()`
Set motor 2 to float/coast (passive stop).

#### `stop_all()`
Stop all motors using brake mode.

#### Encoder Methods

#### `get_encoder1()`
Read encoder 1 position.
- **Returns:** Encoder count (32-bit signed integer)

#### `get_encoder2()`
Read encoder 2 position.
- **Returns:** Encoder count (32-bit signed integer)

#### `reset_encoder1()`
Reset encoder 1 to zero.

#### `reset_encoder2()`
Reset encoder 2 to zero.

#### `reset_encoders()`
Reset both encoders to zero.

---

### HiTechnicServo (Servo Controller)

Controls up to 6 servo motors.

```python
HiTechnicServo(bus=1, address=0x01)
```

#### Servo Control Methods

**`set_servo_position(servo_num, position)`**  
Set servo position (servo_num: 1-6, position: 0-255)

**`set_servo_angle(servo_num, angle)`**  
Set servo by angle (servo_num: 1-6, angle: 0-180 degrees)

**`set_all_servos(positions)`**  
Set all 6 servos at once with a list of positions

**`center_servo(servo_num)`**  
Center a specific servo

**`center_all_servos()`**  
Center all servos

**`set_step_time(step_time)`**  
Set movement smoothing time (0-15 ms, 0 = immediate)

**`enable_servo(servo_num)`** / **`disable_servo(servo_num)`**  
Enable or disable PWM for specific servo

**`enable_all_servos()`** / **`disable_all_servos()`**  
Enable or disable all servos

**`is_servo_moving(servo_num)`**  
Check if servo is currently moving (returns bool)

**`wait_for_servo(servo_num, timeout=5.0)`**  
Wait for servo to finish moving

---

### Cleanup

#### `close()`
Stop all motors and release resources.

## Examples

The `examples/` directory contains several example scripts:

### Full Robot Control (`examples/full_robot_control.py`)
Complete demonstration of 6 motors + 6 servos:
```bash
python3 examples/full_robot_control.py
```

### Basic Motor Control (`examples/basic_control.py`)
Basic motor operations for a single controller:
```bash
python3 examples/basic_control.py
```

### Servo Control (`examples/servo_control.py`)
Comprehensive servo control examples:
```bash
python3 examples/servo_control.py
```

### Six Motor Encoders (`examples/six_motor_encoders.py`)
Monitor encoders for all 6 motors:
```bash
python3 examples/six_motor_encoders.py
```

### Encoder Reading (`examples/encoder_example.py`)
Basic encoder reading:
```bash
python3 examples/encoder_example.py
```

### Position Control (`examples/position_control.py`)
Closed-loop position control using encoders:
```bash
python3 examples/position_control.py
```

## Troubleshooting

### I2C Permission Error
If you get a permission error, add your user to the i2c group:
```bash
sudo usermod -a -G i2c $USER
# Log out and log back in
```

### Device Not Found
- Check physical connections
- Verify I2C is enabled: `ls /dev/i2c*`
- Check device addresses: `sudo i2cdetect -y 1`
- Ensure all controllers are powered
- Verify I2C address configuration matches your hardware

### Multiple Controllers Not Detected
Each motor controller must have a unique I2C address. Use the address selection jumpers on the HiTechnic controllers:
- Controller 1: Address 0x02 (default)
- Controller 2: Address 0x03 (jumper setting)
- Controller 3: Address 0x04 (jumper setting)

Check the HiTechnic documentation for jumper configuration.

### Import Error for smbus
Install smbus2:
```bash
pip3 install smbus2
```

### Motors Not Responding
- Verify motor power supply is connected and adequate
- Check motor connections to controller
- Ensure correct I2C address is used
- Try lower power values first (e.g., 30-50%)
- Test with a single motor controller first

### Servos Not Responding
- Check servo power supply (separate from motor power)
- Verify servo connections
- Ensure servo controller address is correct (default: 0x01)
- Test with center_all_servos() first

## Technical Specifications

### I2C Communication
- Default Addresses: 
  - Motor Controllers: 0x02, 0x03, 0x04
  - Servo Controller: 0x01
- Bus Speed: Standard (100 kHz) or Fast (400 kHz)

### Motor Control
- Controllers: 3 (2 motors each)
- Total Motors: 6
- Resolution: 8-bit (256 levels per direction)
- Power Range: -100 to +100 (percentage)
- Update Rate: Limited by I2C bus speed

### Servo Control
- Servos: 6 per controller
- Position Range: 0-255 (or 0-180° in angle mode)
- Step Time: 0-15 milliseconds (for smooth movement)
- PWM: Individual enable/disable per servo

### Encoders
- Resolution: 32-bit signed integer per motor
- Range: -2,147,483,648 to 2,147,483,647 counts
- Available on all 6 motors

## Safety Notes

- Always ensure adequate power supplies for both motors and servos
- Start with low power values and increase gradually
- Include proper error handling in your code
- Always stop motors when done (use context managers or try/finally blocks)
- Monitor motor and servo temperatures during extended operation
- Ensure proper wiring and connections before powering on
- Test with individual controllers before combining multiple controllers

## License

This library is provided as-is for educational and hobbyist use.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## References

- HiTechnic Motor Controller Documentation
- TETRIX Robotics System
- I2C Protocol Specification
