# HiTechnic TETRIX Library - Quick Reference

## Installation
```bash
pip install smbus2
```

## Basic Usage

### Complete Robot (6 Motors + 6 Servos)
```python
from hitechnic_robot import HiTechnicRobot

with HiTechnicRobot() as robot:
    # Motors
    robot.set_motor(1, 75)  # Motor 1 at 75%
    robot.set_all_motors(60)  # All motors at 60%
    
    # Servos
    robot.set_servo_angle(1, 90)  # Servo 1 to 90°
    robot.center_all_servos()
    
    # Drive
    robot.tank_drive(60, 60)  # Forward
    robot.arcade_drive(60, 30)  # Forward + turn
```

### Single Motor Controller (2 Motors)
```python
from hitechnic_motor import HiTechnicMotor

with HiTechnicMotor(address=0x02) as motor:
    motor.set_motor1_power(50)
    motor.set_motors(60, 80)
    motor.brake_all()
```

### Servo Controller (6 Servos)
```python
from hitechnic_servo import HiTechnicServo

with HiTechnicServo(address=0x01) as servo:
    servo.set_servo_position(1, 127)
    servo.set_servo_angle(2, 90)
    servo.center_all_servos()
```

## I2C Addresses
- Motor Controller 1: 0x02 (Motors 1-2)
- Motor Controller 2: 0x03 (Motors 3-4)
- Motor Controller 3: 0x04 (Motors 5-6)
- Servo Controller: 0x01 (Servos 1-6)

## Key Methods

### Motors
- `set_motor(num, power)` - Set motor power (-100 to 100)
- `set_all_motors(power)` - Set all motors
- `brake_all_motors()` - Stop all motors
- `get_motor_encoder(num)` - Read encoder
- `reset_all_encoders()` - Reset encoders

### Servos
- `set_servo(num, position)` - Position 0-255
- `set_servo_angle(num, angle)` - Angle 0-180°
- `center_all_servos()` - Center all servos

### Drive
- `tank_drive(left, right)` - Tank drive
- `arcade_drive(forward, turn)` - Arcade drive

## Examples
```bash
python3 examples/full_robot_control.py
python3 examples/servo_control.py
python3 examples/six_motor_encoders.py
```
