"""
Manual RC Control Test

Sends RC override commands to ArduPilot to test motor control through the bridge.
Run the ardupilot_bridge.py first, then run this script to control the robot.
"""

import sys
import time
import argparse

try:
    from pymavlink import mavutil
except ImportError:
    print("Error: pymavlink not installed. Install with: pip install pymavlink")
    sys.exit(1)


def send_rc_override(mav, channels):
    """
    Send RC override command
    
    Args:
        mav: MAVLink connection
        channels: List of 18 channel values (1000-2000, 0 = no change)
    """
    mav.mav.rc_channels_override_send(
        mav.target_system,
        mav.target_component,
        *channels
    )


def test_movements(mav):
    """Run through a series of test movements"""
    
    # Neutral position
    neutral = [1500] * 8 + [0] * 10
    
    print("\n1. Neutral position (all centered)")
    send_rc_override(mav, neutral)
    time.sleep(2)
    
    # Forward
    print("2. Moving forward (2 seconds)")
    forward = [1700, 0, 1500] + [0] * 15  # Ch1=1700 (throttle forward), Ch3=1500 (centered)
    send_rc_override(mav, forward)
    time.sleep(2)
    
    # Stop
    print("3. Stop")
    send_rc_override(mav, neutral)
    time.sleep(1)
    
    # Backward
    print("4. Moving backward (2 seconds)")
    backward = [1300, 0, 1500] + [0] * 15  # Ch1=1300 (throttle backward)
    send_rc_override(mav, backward)
    time.sleep(2)
    
    # Stop
    print("5. Stop")
    send_rc_override(mav, neutral)
    time.sleep(1)
    
    # Turn left
    print("6. Turning left (2 seconds)")
    left = [1500, 0, 1300] + [0] * 15  # Ch3=1300 (turn left)
    send_rc_override(mav, left)
    time.sleep(2)
    
    # Stop
    print("7. Stop")
    send_rc_override(mav, neutral)
    time.sleep(1)
    
    # Turn right
    print("8. Turning right (2 seconds)")
    right = [1500, 0, 1700] + [0] * 15  # Ch3=1700 (turn right)
    send_rc_override(mav, right)
    time.sleep(2)
    
    # Stop
    print("9. Stop")
    send_rc_override(mav, neutral)
    time.sleep(1)
    
    # Forward + turn
    print("10. Forward while turning right (2 seconds)")
    forward_right = [1650, 0, 1650] + [0] * 15
    send_rc_override(mav, forward_right)
    time.sleep(2)
    
    # Final stop
    print("11. Final stop")
    send_rc_override(mav, neutral)
    
    print("\n✓ Test sequence complete!")


def interactive_control(mav):
    """Interactive keyboard control"""
    
    print("\nInteractive Control Mode")
    print("=" * 40)
    print("Controls:")
    print("  W - Forward")
    print("  S - Backward")
    print("  A - Turn left")
    print("  D - Turn right")
    print("  Q - Forward + left")
    print("  E - Forward + right")
    print("  SPACE - Stop")
    print("  X - Exit")
    print("=" * 40)
    
    try:
        import readchar
    except ImportError:
        print("Error: readchar not installed. Install with: pip install readchar")
        return
    
    throttle = 1500
    steering = 1500
    
    neutral = [1500] * 8 + [0] * 10
    
    try:
        while True:
            key = readchar.readkey()
            
            if key.lower() == 'w':
                throttle = 1700
                steering = 1500
                print("Forward")
            elif key.lower() == 's':
                throttle = 1300
                steering = 1500
                print("Backward")
            elif key.lower() == 'a':
                throttle = 1500
                steering = 1300
                print("Turn left")
            elif key.lower() == 'd':
                throttle = 1500
                steering = 1700
                print("Turn right")
            elif key.lower() == 'q':
                throttle = 1650
                steering = 1300
                print("Forward + left")
            elif key.lower() == 'e':
                throttle = 1650
                steering = 1700
                print("Forward + right")
            elif key == ' ':
                throttle = 1500
                steering = 1500
                print("Stop")
            elif key.lower() == 'x':
                print("Exiting...")
                send_rc_override(mav, neutral)
                break
            else:
                continue
            
            # Send command
            channels = [throttle, 0, steering] + [0] * 15
            send_rc_override(mav, channels)
            
    except KeyboardInterrupt:
        print("\nStopping...")
        send_rc_override(mav, neutral)


def main():
    parser = argparse.ArgumentParser(description='Manual RC control test for ArduPilot bridge')
    
    parser.add_argument('--connection', '-c',
                       default='udpin:127.0.0.1:14550',
                       help='MAVLink connection string (default: udpin:127.0.0.1:14550)')
    
    parser.add_argument('--mode', '-m',
                       choices=['test', 'interactive'],
                       default='test',
                       help='Control mode: test (automated) or interactive (keyboard)')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("Manual RC Control Test")
    print("=" * 60)
    print(f"Connecting to {args.connection}...")
    
    try:
        # Connect to ArduPilot
        mav = mavutil.mavlink_connection(args.connection)
        
        print("Waiting for heartbeat...")
        mav.wait_heartbeat()
        print(f"✓ Connected to system {mav.target_system}, component {mav.target_component}")
        
        if args.mode == 'test':
            print("\nRunning automated test sequence...")
            print("⚠️  WARNING: Motors will move! Ensure robot is safe to operate.")
            print("Press Ctrl+C within 3 seconds to abort...")
            time.sleep(3)
            
            test_movements(mav)
            
        elif args.mode == 'interactive':
            print("\n⚠️  WARNING: Motors will respond to keyboard input!")
            print("Ensure robot is safe to operate.")
            input("Press Enter to start interactive control...")
            
            interactive_control(mav)
        
        mav.close()
        print("\n✓ Test complete")
        
    except KeyboardInterrupt:
        print("\n✗ Aborted by user")
        return 1
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        return 1
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
