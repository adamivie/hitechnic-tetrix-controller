# ArduPilot Integration Quick Start

## Installation

```bash
cd hitechnic/ardupilot
pip3 install -r requirements.txt
```

## Quick Test

1. **Test Hardware:**
   ```bash
   cd ..
   python3 examples/full_robot_control.py
   ```

2. **Test MAVLink:**
   ```bash
   cd ardupilot
   python3 examples/test_mavlink_connection.py
   ```

3. **Run Bridge:**
   ```bash
   python3 ardupilot_bridge.py
   ```

4. **Test Control:**
   ```bash
   # In another terminal
   python3 examples/manual_rc_control.py --mode test
   ```

## Configuration Modes

### Tank Drive (Default)
- Left motors: 1, 2, 3
- Right motors: 4, 5, 6
- RC Channel 1: Throttle
- RC Channel 3: Steering

### Direct Mode
Each motor controlled by its own RC channel.

Edit `ardupilot_config.yaml` to change modes.

## Common Issues

**Bridge won't start:**
- Check I2C: `sudo i2cdetect -y 1`
- Verify pymavlink installed: `pip3 list | grep pymavlink`

**No MAVLink connection:**
- Check ArduPilot is running
- Verify connection string
- Try: `python3 examples/test_mavlink_connection.py`

**Motors don't move:**
- Check configuration file
- Enable verbose: `python3 ardupilot_bridge.py --verbose`
- Test RC override: `python3 examples/manual_rc_control.py`

## Service Setup

Run automatically on boot:

```bash
sudo cp ardupilot-bridge.service /etc/systemd/system/
sudo systemctl enable ardupilot-bridge
sudo systemctl start ardupilot-bridge
```
