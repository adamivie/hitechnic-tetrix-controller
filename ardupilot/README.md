# HiTechnic ArduPilot Integration

Integration of HiTechnic TETRIX motor and servo controllers with ArduPilot Rover firmware.

## Overview

This fork provides a MAVLink bridge that allows ArduPilot to control HiTechnic motor and servo controllers through I2C. The bridge runs on a Raspberry Pi (or similar companion computer) connected to both ArduPilot and the HiTechnic controllers.

## Architecture

```
┌─────────────────┐         MAVLink (UDP/Serial)        ┌──────────────────┐
│                 │◄──────────────────────────────────►│                  │
│   ArduPilot     │                                     │  Raspberry Pi    │
│   (Rover)       │                                     │  (Bridge)        │
└─────────────────┘                                     └──────────────────┘
                                                                │
                                                                │ I2C
                                                                ▼
                                                        ┌──────────────────┐
                                                        │   HiTechnic      │
                                                        │   Controllers    │
                                                        │  - 6 Motors      │
                                                        │  - 6 Servos      │
                                                        └──────────────────┘
```

## Features

- ✅ Full MAVLink integration with ArduPilot Rover
- ✅ Tank drive and skid steer support
- ✅ Direct motor channel mapping
- ✅ 6 servo channels mapped to RC outputs
- ✅ Encoder telemetry feedback to ArduPilot
- ✅ Configurable channel mapping
- ✅ Hot-swappable configuration files

## Hardware Requirements

- Raspberry Pi (3B+, 4, or Zero 2 W recommended)
- 3× HiTechnic DC Motor Controllers (6 motors total)
- 1× HiTechnic Servo Controller (6 servos)
- ArduPilot-compatible flight controller (Pixhawk, Cube, etc.)
- I2C connection to HiTechnic controllers
- MAVLink connection (USB, Serial, or WiFi) between ArduPilot and Raspberry Pi

## Installation

### 1. Install Base Library

First, install the HiTechnic library on your Raspberry Pi:

```bash
cd /home/pi
git clone https://github.com/yourusername/hitechnic.git
cd hitechnic
```

### 2. Install Dependencies

```bash
pip3 install pymavlink pyyaml smbus2
```

### 3. Enable I2C

```bash
sudo raspi-config
# Navigate to: Interface Options -> I2C -> Enable
```

### 4. Verify Hardware

Check that all controllers are detected:

```bash
sudo i2cdetect -y 1
```

You should see devices at addresses 0x01, 0x02, 0x03, and 0x04.

## Configuration

### ArduPilot Parameters

Configure ArduPilot for external motor/servo control:

```
# Set RC input for override
RC_OVERRIDE_TIME = 3  # Timeout in seconds

# Configure for external control
SYSID_MYGCS = 255  # Accept commands from any GCS

# Optional: Disable internal motor mixing if using external control
MOT_PWM_TYPE = 0  # Normal PWM (if using servos as motors in AP)
```

### Bridge Configuration

Edit `ardupilot_config.yaml` or `ardupilot_config.json`:

#### Tank Drive Mode (Default)

```yaml
motor_mapping:
  mode: tank
  left_motors: [1, 2, 3]    # Left side motors
  right_motors: [4, 5, 6]   # Right side motors
  throttle_channel: 1       # RC channel for forward/backward
  steering_channel: 3       # RC channel for turning
  reverse: false
```

#### Direct Mode (Individual Motor Control)

```yaml
motor_mapping:
  mode: direct
  direct_channels:
    1: 1  # Motor 1 controlled by RC channel 1
    2: 2  # Motor 2 controlled by RC channel 2
    3: 3  # Motor 3 controlled by RC channel 3
    4: 4  # Motor 4 controlled by RC channel 4
    5: 5  # Motor 5 controlled by RC channel 5
    6: 6  # Motor 6 controlled by RC channel 6
```

#### Servo Mapping

```yaml
servo_mapping:
  1:
    channel: 5  # ArduPilot servo output 5
    servo: 1    # Controls HiTechnic servo 1
  2:
    channel: 6
    servo: 2
  # ... continue for all 6 servos
```

## Running the Bridge

### Basic Usage

```bash
cd /home/pi/hitechnic/ardupilot
python3 ardupilot_bridge.py
```

### With Custom Configuration

```bash
python3 ardupilot_bridge.py --config my_config.yaml
```

### With Custom MAVLink Connection

```bash
# UDP connection (default)
python3 ardupilot_bridge.py --connection udpin:0.0.0.0:14550

# Serial connection
python3 ardupilot_bridge.py --connection /dev/ttyACM0:57600

# TCP connection
python3 ardupilot_bridge.py --connection tcp:192.168.1.100:5760
```

### Run as System Service

Create a systemd service for automatic startup:

```bash
sudo nano /etc/systemd/system/ardupilot-bridge.service
```

Add the following content:

```ini
[Unit]
Description=ArduPilot HiTechnic Bridge
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/hitechnic/ardupilot
ExecStart=/usr/bin/python3 /home/pi/hitechnic/ardupilot/ardupilot_bridge.py
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

Enable and start the service:

```bash
sudo systemctl enable ardupilot-bridge.service
sudo systemctl start ardupilot-bridge.service
sudo systemctl status ardupilot-bridge.service
```

## Testing

### 1. Test HiTechnic Controllers

First, verify hardware works:

```bash
cd /home/pi/hitechnic
python3 examples/full_robot_control.py
```

### 2. Test MAVLink Connection

Use MAVProxy to test the connection:

```bash
pip3 install MAVProxy
mavproxy.py --master=/dev/ttyACM0 --baudrate=57600 --out=udp:127.0.0.1:14550
```

### 3. Test Bridge

In another terminal:

```bash
python3 ardupilot_bridge.py --verbose
```

### 4. Send Test Commands

Using MAVProxy:

```
rc 1 1500  # Center throttle
rc 3 1500  # Center steering
rc 1 1700  # Forward
rc 3 1300  # Turn left
```

## Mission Planner Setup

### Connection

1. Connect Mission Planner to ArduPilot (serial or UDP)
2. Set up RC override for manual control
3. The bridge will receive RC commands and control motors/servos

### Telemetry

The bridge sends encoder data as `NAMED_VALUE_INT` messages:
- `ENC1` through `ENC6` for each motor's encoder

View in Mission Planner under "Quick" tab or custom screens.

## Troubleshooting

### Bridge Won't Connect

```bash
# Check MAVLink connection
python3 -c "from pymavlink import mavutil; m = mavutil.mavlink_connection('udpin:0.0.0.0:14550'); m.wait_heartbeat(); print('Connected')"

# Check ArduPilot is sending heartbeats
mavproxy.py --master=udpin:0.0.0.0:14550
```

### Motors Not Responding

1. Verify I2C connection: `sudo i2cdetect -y 1`
2. Test motors directly: `python3 ../examples/full_robot_control.py`
3. Check channel mapping in config file
4. Enable verbose logging: `--verbose`

### Incorrect Direction

1. Set `reverse: true` in motor_mapping
2. Swap left_motors and right_motors
3. Adjust steering_channel sign

### Encoder Values Not Showing

1. Verify `send_encoders: true` in config
2. Check Mission Planner is receiving NAMED_VALUE_INT messages
3. Increase encoder_rate_hz if needed

## Advanced Configuration

### Multiple Robots

Run multiple bridges with different system IDs:

```yaml
mavlink:
  system_id: 2  # Different ID for each robot
  component_id: 191
```

### Custom PWM Ranges

Modify PWM conversion in `ardupilot_bridge.py`:

```python
PWM_MIN = 1000
PWM_CENTER = 1500
PWM_MAX = 2000
```

### Encoder Scaling

Add encoder scaling in the bridge for accurate odometry.

## Safety Notes

- ⚠️ Always test in a safe area
- ⚠️ Keep an emergency stop readily accessible
- ⚠️ Monitor motor temperatures during initial testing
- ⚠️ Ensure adequate power supply for all motors
- ⚠️ Set appropriate failsafe modes in ArduPilot

## Integration with ArduPilot Features

### Navigation

ArduPilot's navigation features (AUTO mode, waypoints, etc.) will work automatically through the bridge.

### Failsafe

Configure ArduPilot failsafes normally - the bridge will stop motors if connection is lost.

### Logging

ArduPilot logs all commands, and the bridge logs encoder data.

## Examples

See `examples/` directory for:
- `test_mavlink_connection.py` - Test MAVLink connectivity
- `manual_rc_control.py` - Manual RC override testing
- `encoder_telemetry_monitor.py` - Monitor encoder feedback

## Contributing

Contributions welcome! Please test thoroughly before submitting PRs.

## License

Same as main HiTechnic library.

## Support

For issues, please provide:
- Bridge log output (`--verbose`)
- ArduPilot log file
- Configuration file
- I2C detection output
