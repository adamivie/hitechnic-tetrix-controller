# HiTechnic TETRIX Motor & Servo Controller Library

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)

A comprehensive Python library for controlling HiTechnic motor and servo controllers used with TETRIX robotics components via I2C communication. Includes full ArduPilot Rover integration for autonomous vehicle applications.

![HiTechnic TETRIX](https://img.shields.io/badge/HiTechnic-TETRIX-green)
![ArduPilot](https://img.shields.io/badge/ArduPilot-Rover-red)

## ✨ Features

### Core Library
- **6 DC Motors**: Control up to 6 DC motors using 3 motor controllers
- **6 Servos**: Control up to 6 servo motors using 1 servo controller
- Variable power control for motors (-100% to +100%)
- Precise servo positioning (0-255 or 0-180°)
- Multiple stopping modes (brake, float/coast)
- Encoder support for position tracking on all motors
- Unified robot controller for simplified control
- Tank drive and arcade drive functions
- Context manager support for safe resource handling

### ArduPilot Integration
- Full MAVLink bridge for ArduPilot Rover
- Tank drive and skid steer support
- Direct motor channel mapping
- 6 servo channels mapped to RC outputs
- Encoder telemetry feedback to ArduPilot
- Configurable channel mapping
- Autonomous navigation ready

## 📦 Installation

### Basic Installation

```bash
git clone https://github.com/yourusername/hitechnic-tetrix-controller.git
cd hitechnic-tetrix-controller
pip install -r requirements.txt
```

### Enable I2C (Raspberry Pi)

```bash
sudo raspi-config
# Navigate to: Interface Options -> I2C -> Enable
```

### Verify Hardware

```bash
sudo i2cdetect -y 1
```

You should see devices at addresses 0x01, 0x02, 0x03, and 0x04.

## 🚀 Quick Start

### Simple Robot Control (6 Motors + 6 Servos)

```python
from hitechnic_robot import HiTechnicRobot
import time

# Initialize the complete robot
with HiTechnicRobot() as robot:
    # Control motors
    robot.set_motor(1, 75)  # Motor 1 at 75%
    robot.set_motors(50, 60, 70, 80, 90, 100)  # Set all 6 motors
    
    # Tank drive
    robot.tank_drive(60, 60)  # Forward
    time.sleep(2)
    robot.tank_drive(30, 70)  # Turn left
    
    # Control servos
    robot.set_servo_angle(1, 90)  # Servo 1 to 90 degrees
    robot.center_all_servos()  # Center all servos
```

### ArduPilot Integration

```bash
# Install ArduPilot dependencies
cd ardupilot
pip install -r requirements.txt

# Run the MAVLink bridge
python3 ardupilot_bridge.py --config ardupilot_config.yaml
```

See [ArduPilot README](ardupilot/README.md) for detailed setup.

## 📚 Documentation

- **[Main README](README.md)** - Complete library documentation
- **[Quick Start Guide](QUICKSTART.md)** - Get started quickly
- **[ArduPilot Integration](ardupilot/README.md)** - Full ArduPilot setup guide
- **[API Reference](README.md#api-reference)** - Complete API documentation

## 🎯 Examples

### Basic Motor Control
```bash
python3 examples/basic_control.py
```

### Full Robot Control (6 Motors + 6 Servos)
```bash
python3 examples/full_robot_control.py
```

### Servo Control
```bash
python3 examples/servo_control.py
```

### Encoder Monitoring
```bash
python3 examples/six_motor_encoders.py
```

### ArduPilot Testing
```bash
python3 ardupilot/examples/test_mavlink_connection.py
python3 ardupilot/examples/manual_rc_control.py
```

## 🔧 Hardware Requirements

### Standard Configuration
- 3× HiTechnic DC Motor Controllers (2 motors each = 6 total)
- 1× HiTechnic Servo Controller (6 servos)
- Raspberry Pi (3B+, 4, or Zero 2 W recommended)
- TETRIX DC motors and servos
- Proper power supply for motors and servos

### ArduPilot Configuration (Additional)
- ArduPilot-compatible flight controller (Pixhawk, Cube, etc.)
- MAVLink connection (USB, Serial, or WiFi)

## 🏗️ Project Structure

```
hitechnic/
├── hitechnic_motor.py          # Motor controller (2 motors per controller)
├── hitechnic_servo.py          # Servo controller (6 servos)
├── hitechnic_robot.py          # Unified robot controller
├── __init__.py                 # Package initialization
├── examples/                   # Example scripts
│   ├── basic_control.py
│   ├── full_robot_control.py
│   ├── servo_control.py
│   ├── encoder_example.py
│   ├── position_control.py
│   └── six_motor_encoders.py
├── ardupilot/                  # ArduPilot integration
│   ├── ardupilot_bridge.py
│   ├── ardupilot_config.yaml
│   ├── examples/
│   └── README.md
├── README.md
├── QUICKSTART.md
├── LICENSE
└── requirements.txt
```

## 🔌 I2C Address Configuration

Default addresses:
- **Motor Controller 1**: 0x02 (Motors 1-2)
- **Motor Controller 2**: 0x03 (Motors 3-4)
- **Motor Controller 3**: 0x04 (Motors 5-6)
- **Servo Controller**: 0x01 (Servos 1-6)

Configure addresses using jumpers on the HiTechnic controllers.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup

```bash
git clone https://github.com/yourusername/hitechnic-tetrix-controller.git
cd hitechnic-tetrix-controller
pip install -r requirements.txt
```

### Running Tests

```bash
# Test hardware
python3 examples/full_robot_control.py

# Test ArduPilot integration
python3 ardupilot/examples/test_mavlink_connection.py
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Safety Notes

- Always ensure adequate power supplies for both motors and servos
- Start with low power values and increase gradually
- Include proper error handling in your code
- Always stop motors when done (use context managers)
- Monitor motor and servo temperatures during operation
- Test in a safe environment before deployment

## 🐛 Troubleshooting

### I2C Device Not Found
```bash
sudo i2cdetect -y 1
sudo usermod -a -G i2c $USER
# Log out and back in
```

### Motors Not Responding
- Verify motor power supply
- Check I2C connections
- Test with lower power values
- Check configuration addresses

### MAVLink Connection Issues (ArduPilot)
```bash
python3 ardupilot/examples/test_mavlink_connection.py
```

See [README.md](README.md) for detailed troubleshooting.

## 📧 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/hitechnic-tetrix-controller/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/hitechnic-tetrix-controller/discussions)

## 🌟 Acknowledgments

- HiTechnic for the TETRIX robotics system
- ArduPilot development team
- TETRIX robotics community

## 📊 Status

- ✅ Core motor control - **Stable**
- ✅ Servo control - **Stable**
- ✅ Unified robot controller - **Stable**
- ✅ ArduPilot integration - **Beta**
- 🔄 ROS integration - **Planned**

## 🗺️ Roadmap

- [ ] ROS/ROS2 integration
- [ ] Web-based configuration interface
- [ ] Advanced PID control examples
- [ ] Computer vision integration examples
- [ ] Multi-robot coordination examples

---

**Made with ❤️ for the TETRIX robotics community**
