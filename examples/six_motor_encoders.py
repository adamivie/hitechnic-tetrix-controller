"""
Example showing encoder monitoring for all 6 motors
"""

import time
import sys
import os

# Add parent directory to path to import the library
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from hitechnic_robot import HiTechnicRobot


def main():
    """Demonstrate encoder reading for all motors"""
    
    # Initialize the robot controller
    robot = HiTechnicRobot(bus=1, enable_servos=False)
    
    try:
        print("HiTechnic Robot Controller - 6 Motor Encoder Example")
        print("=" * 60)
        
        # Reset all encoders
        print("\nResetting all encoders...")
        robot.reset_all_encoders()
        time.sleep(0.5)
        
        # Display initial values
        encoders = robot.get_all_encoders()
        print("Initial encoder values:")
        for i, enc in enumerate(encoders):
            print(f"  Motor {i+1}: {enc}")
        
        # Run all motors and monitor encoders
        print("\nRunning all motors at 50% power...")
        print("Encoder readings:")
        print("Time | M1     | M2     | M3     | M4     | M5     | M6")
        print("-" * 60)
        
        robot.set_all_motors(50)
        
        start_time = time.time()
        while time.time() - start_time < 5:
            elapsed = time.time() - start_time
            encoders = robot.get_all_encoders()
            
            # Format output
            enc_str = " | ".join([f"{enc:6d}" for enc in encoders])
            print(f"{elapsed:4.1f} | {enc_str}")
            
            time.sleep(0.5)
        
        robot.brake_all_motors()
        time.sleep(1)
        
        # Final readings
        encoders = robot.get_all_encoders()
        print("\nFinal encoder values:")
        for i, enc in enumerate(encoders):
            print(f"  Motor {i+1}: {enc}")
        
        # Test differential speeds
        print("\n\nRunning motors at different speeds...")
        robot.reset_all_encoders()
        time.sleep(0.5)
        
        # Set motors to different speeds
        speeds = [30, 40, 50, 60, 70, 80]
        robot.set_motors(*speeds)
        
        print("\nMotor speeds: 30%, 40%, 50%, 60%, 70%, 80%")
        print("Encoder readings:")
        print("Time | M1     | M2     | M3     | M4     | M5     | M6")
        print("-" * 60)
        
        start_time = time.time()
        while time.time() - start_time < 5:
            elapsed = time.time() - start_time
            encoders = robot.get_all_encoders()
            
            # Format output
            enc_str = " | ".join([f"{enc:6d}" for enc in encoders])
            print(f"{elapsed:4.1f} | {enc_str}")
            
            time.sleep(0.5)
        
        robot.brake_all_motors()
        
        # Final comparison
        encoders = robot.get_all_encoders()
        print("\nFinal encoder values:")
        for i, enc in enumerate(encoders):
            speed = speeds[i]
            print(f"  Motor {i+1} ({speed:2d}%): {enc:6d} counts")
        
        # Calculate average counts per percent power
        print("\nEncoder counts per power percentage:")
        for i, enc in enumerate(encoders):
            speed = speeds[i]
            if speed > 0:
                counts_per_percent = enc / speed
                print(f"  Motor {i+1}: {counts_per_percent:.1f} counts/%")
        
        print("\nExample complete!")
        
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Always stop motors when done
        robot.stop_all()
        robot.close()
        print("Motors stopped and controller closed")


if __name__ == "__main__":
    main()
