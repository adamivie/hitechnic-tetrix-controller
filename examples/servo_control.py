"""
Servo control examples for HiTechnic Servo Controller
"""

import time
import sys
import os

# Add parent directory to path to import the library
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from hitechnic_servo import HiTechnicServo


def main():
    """Demonstrate servo control"""
    
    # Initialize the servo controller
    servo = HiTechnicServo(bus=1, address=0x01)
    
    try:
        print("HiTechnic Servo Controller - Servo Control Example")
        print("=" * 50)
        
        # Example 1: Center all servos
        print("\n1. Centering all servos...")
        servo.center_all_servos()
        time.sleep(2)
        
        # Example 2: Individual servo control by position
        print("\n2. Moving servos individually (by position 0-255)...")
        positions = [50, 100, 150, 200, 255, 127]
        for i, pos in enumerate(positions):
            print(f"   Servo {i+1} to position {pos}")
            servo.set_servo_position(i+1, pos)
            time.sleep(0.5)
        
        time.sleep(1)
        
        # Example 3: Control by angle
        print("\n3. Moving servos by angle (0-180 degrees)...")
        servo.set_servo_angle(1, 0)
        print("   Servo 1: 0°")
        time.sleep(1)
        
        servo.set_servo_angle(1, 90)
        print("   Servo 1: 90°")
        time.sleep(1)
        
        servo.set_servo_angle(1, 180)
        print("   Servo 1: 180°")
        time.sleep(1)
        
        # Example 4: Sweep servo
        print("\n4. Sweeping servo 2 from 0° to 180°...")
        for angle in range(0, 181, 10):
            servo.set_servo_angle(2, angle)
            time.sleep(0.1)
        
        time.sleep(0.5)
        
        print("   Sweeping back from 180° to 0°...")
        for angle in range(180, -1, -10):
            servo.set_servo_angle(2, angle)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Example 5: Set all servos at once
        print("\n5. Setting all servos to different positions...")
        servo.set_all_servos([0, 51, 102, 153, 204, 255])
        time.sleep(2)
        
        # Example 6: Smooth movement with step time
        print("\n6. Smooth servo movement (step time = 10)...")
        servo.set_step_time(10)
        
        servo.set_servo_position(3, 0)
        time.sleep(0.5)
        
        print("   Moving servo 3 slowly to position 255...")
        servo.set_servo_position(3, 255)
        
        # Wait for servo to finish moving
        print("   Waiting for movement to complete...")
        servo.wait_for_servo(3, timeout=5)
        print("   Movement complete!")
        
        # Reset step time to immediate
        servo.set_step_time(0)
        time.sleep(1)
        
        # Example 7: Wave pattern
        print("\n7. Wave pattern across all servos...")
        for offset in range(0, 180, 10):
            for i in range(1, 7):
                angle = (offset + i * 30) % 180
                servo.set_servo_angle(i, angle)
            time.sleep(0.1)
        
        time.sleep(1)
        
        # Example 8: Enable/disable servos
        print("\n8. Disabling servo 4, moving others...")
        servo.disable_servo(4)
        
        for i in [1, 2, 3, 5, 6]:
            servo.set_servo_angle(i, 90)
        
        time.sleep(2)
        
        print("   Re-enabling servo 4...")
        servo.enable_servo(4)
        servo.set_servo_angle(4, 90)
        time.sleep(1)
        
        # Final: Return to center
        print("\n9. Returning all servos to center...")
        servo.center_all_servos()
        time.sleep(1)
        
        print("\nExample complete!")
        
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Center servos and clean up
        servo.center_all_servos()
        servo.close()
        print("Servos centered and controller closed")


if __name__ == "__main__":
    main()
