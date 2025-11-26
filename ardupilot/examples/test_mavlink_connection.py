"""
Test MAVLink connection to ArduPilot

This script tests the MAVLink connection between the Raspberry Pi and ArduPilot.
Use this to verify connectivity before running the full bridge.
"""

import sys
import time
import argparse

try:
    from pymavlink import mavutil
except ImportError:
    print("Error: pymavlink not installed. Install with: pip install pymavlink")
    sys.exit(1)


def test_connection(connection_string, timeout=10):
    """
    Test MAVLink connection
    
    Args:
        connection_string: MAVLink connection string
        timeout: Timeout in seconds
    """
    print(f"Connecting to {connection_string}...")
    print(f"Timeout: {timeout} seconds\n")
    
    try:
        # Create connection
        mav = mavutil.mavlink_connection(connection_string)
        
        # Wait for heartbeat
        print("Waiting for heartbeat...")
        start_time = time.time()
        
        msg = mav.wait_heartbeat(timeout=timeout)
        
        if msg:
            elapsed = time.time() - start_time
            print(f"✓ Heartbeat received! ({elapsed:.2f}s)")
            print(f"  System ID: {mav.target_system}")
            print(f"  Component ID: {mav.target_component}")
            print(f"  MAVLink version: {msg.mavlink_version}")
            print(f"  Autopilot type: {msg.autopilot}")
            print(f"  Vehicle type: {msg.type}")
            
            # Try to receive a few more messages
            print("\nReceiving messages for 5 seconds...")
            msg_count = 0
            msg_types = set()
            
            start_time = time.time()
            while time.time() - start_time < 5:
                msg = mav.recv_match(blocking=False, timeout=0.1)
                if msg:
                    msg_count += 1
                    msg_types.add(msg.get_type())
            
            print(f"✓ Received {msg_count} messages")
            print(f"  Message types: {', '.join(sorted(msg_types))}")
            
            # Send a test heartbeat
            print("\nSending test heartbeat...")
            mav.mav.heartbeat_send(
                mavutil.mavlink.MAV_TYPE_ONBOARD_CONTROLLER,
                mavutil.mavlink.MAV_AUTOPILOT_INVALID,
                0, 0, 0
            )
            print("✓ Heartbeat sent")
            
            mav.close()
            print("\n✓ Connection test PASSED")
            return True
            
        else:
            print("✗ No heartbeat received within timeout")
            return False
            
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description='Test MAVLink connection to ArduPilot')
    
    parser.add_argument('--connection', '-c',
                       default='udpin:0.0.0.0:14550',
                       help='MAVLink connection string (default: udpin:0.0.0.0:14550)')
    
    parser.add_argument('--timeout', '-t',
                       type=int,
                       default=10,
                       help='Connection timeout in seconds (default: 10)')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("ArduPilot MAVLink Connection Test")
    print("=" * 60)
    
    success = test_connection(args.connection, args.timeout)
    
    if success:
        print("\n✓ Your MAVLink connection is working!")
        print("  You can now run the ardupilot_bridge.py")
    else:
        print("\n✗ Connection test failed")
        print("\nTroubleshooting:")
        print("  1. Check that ArduPilot is running")
        print("  2. Verify the connection string is correct")
        print("  3. Check firewall settings (for UDP)")
        print("  4. Ensure serial device permissions (for serial)")
        print("  5. Try: sudo usermod -a -G dialout $USER")
    
    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
