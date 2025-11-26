"""
Encoder Telemetry Monitor

Monitors encoder telemetry being sent from the bridge to ArduPilot.
Run this while the bridge is running to see encoder values in real-time.
"""

import sys
import time
import argparse

try:
    from pymavlink import mavutil
except ImportError:
    print("Error: pymavlink not installed. Install with: pip install pymavlink")
    sys.exit(1)


def monitor_encoders(connection_string, duration=60):
    """
    Monitor encoder telemetry
    
    Args:
        connection_string: MAVLink connection string
        duration: How long to monitor (seconds)
    """
    print(f"Connecting to {connection_string}...")
    
    try:
        mav = mavutil.mavlink_connection(connection_string)
        
        print("Waiting for heartbeat...")
        mav.wait_heartbeat()
        print(f"✓ Connected to system {mav.target_system}\n")
        
        # Store encoder values
        encoders = {}
        
        print("Monitoring encoder telemetry (Ctrl+C to stop)...")
        print("=" * 80)
        print(f"{'Time':<10} {'ENC1':<10} {'ENC2':<10} {'ENC3':<10} {'ENC4':<10} {'ENC5':<10} {'ENC6':<10}")
        print("=" * 80)
        
        start_time = time.time()
        last_print = 0
        
        while True:
            if duration > 0 and time.time() - start_time > duration:
                break
            
            msg = mav.recv_match(blocking=False, timeout=0.1)
            
            if msg is None:
                continue
            
            msg_type = msg.get_type()
            
            if msg_type == 'NAMED_VALUE_INT':
                # Encoder telemetry
                name = msg.name.decode('utf-8').strip('\x00')
                value = msg.value
                
                if name.startswith('ENC'):
                    encoders[name] = value
            
            # Print every 0.5 seconds
            if time.time() - last_print > 0.5:
                elapsed = time.time() - start_time
                
                enc_str = f"{elapsed:>9.1f} "
                for i in range(1, 7):
                    enc_name = f'ENC{i}'
                    enc_val = encoders.get(enc_name, 0)
                    enc_str += f"{enc_val:>9d} "
                
                print(enc_str)
                last_print = time.time()
        
        print("=" * 80)
        print("\nFinal encoder values:")
        for i in range(1, 7):
            enc_name = f'ENC{i}'
            value = encoders.get(enc_name, 0)
            print(f"  {enc_name}: {value}")
        
        mav.close()
        print("\n✓ Monitoring complete")
        return True
        
    except KeyboardInterrupt:
        print("\n\n✓ Stopped by user")
        return True
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description='Monitor encoder telemetry from ArduPilot bridge')
    
    parser.add_argument('--connection', '-c',
                       default='udpin:127.0.0.1:14550',
                       help='MAVLink connection string (default: udpin:127.0.0.1:14550)')
    
    parser.add_argument('--duration', '-d',
                       type=int,
                       default=0,
                       help='Duration to monitor in seconds (0 = infinite, default: 0)')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("Encoder Telemetry Monitor")
    print("=" * 60)
    
    success = monitor_encoders(args.connection, args.duration)
    
    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
