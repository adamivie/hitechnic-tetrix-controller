"""
Complete robot control example with 6 motors and 6 servos
"""

import time
import sys
import os

# Add parent directory to path to import the library
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from hitechnic_robot import HiTechnicRobot


def main():
    """Demonstrate full robot control"""
    
    # Initialize the robot controller
    # Default addresses: Motors at 0x02, 0x03, 0x04 and Servos at 0x01
    robot = HiTechnicRobot(bus=1)
    
    try:
        print("HiTechnic Robot Controller - Full System Example")
        print("=" * 60)
        print("6 DC Motors + 6 Servos")
        print("=" * 60)
        
        # Test 1: Individual motor control
        print("\n1. Testing individual motors...")
        for motor_num in range(1, 7):
            print(f"   Motor {motor_num} forward at 50%")
            robot.set_motor(motor_num, 50)
            time.sleep(1)
            robot.brake_motor(motor_num)
            time.sleep(0.5)
        
        # Test 2: All motors together
        print("\n2. All motors forward at 60% for 2 seconds...")
        robot.set_all_motors(60)
        time.sleep(2)
        robot.brake_all_motors()
        time.sleep(1)
        
        # Test 3: Set specific motors
        print("\n3. Setting motors with different speeds...")
        robot.set_motors(30, 40, 50, 60, 70, 80)
        time.sleep(2)
        robot.brake_all_motors()
        time.sleep(1)
        
        # Test 4: Tank drive
        print("\n4. Tank drive - forward...")
        robot.tank_drive(60, 60)
        time.sleep(2)
        
        print("   Tank drive - turn left...")
        robot.tank_drive(30, 70)
        time.sleep(2)
        
        print("   Tank drive - turn right...")
        robot.tank_drive(70, 30)
        time.sleep(2)
        
        robot.brake_all_motors()
        time.sleep(1)
        
        # Test 5: Arcade drive
        print("\n5. Arcade drive - forward...")
        robot.arcade_drive(60, 0)
        time.sleep(2)
        
        print("   Arcade drive - forward and turn right...")
        robot.arcade_drive(60, 30)
        time.sleep(2)
        
        robot.brake_all_motors()
        time.sleep(1)
        
        # Test 6: Individual servos
        print("\n6. Testing individual servos...")
        for servo_num in range(1, 7):
            print(f"   Servo {servo_num} to position 200")
            robot.set_servo(servo_num, 200)
            time.sleep(0.5)
            robot.set_servo(servo_num, 50)
            time.sleep(0.5)
        
        # Test 7: Center all servos
        print("\n7. Centering all servos...")
        robot.center_all_servos()
        time.sleep(1)
        
        # Test 8: Servo angles
        print("\n8. Setting servos by angle...")
        print("   Servos to 0 degrees")
        for i in range(1, 7):
            robot.set_servo_angle(i, 0)
        time.sleep(1)
        
        print("   Servos to 90 degrees")
        for i in range(1, 7):
            robot.set_servo_angle(i, 90)
        time.sleep(1)
        
        print("   Servos to 180 degrees")
        for i in range(1, 7):
            robot.set_servo_angle(i, 180)
        time.sleep(1)
        
        # Test 9: Set all servos at once
        print("\n9. Setting all servos to different positions...")
        robot.set_servos(50, 100, 150, 200, 127, 75)
        time.sleep(2)
        
        # Test 10: Combined motor and servo control
        print("\n10. Combined motor and servo control...")
        print("    Motors running while servos move")
        robot.set_all_motors(40)
        
        for angle in range(0, 181, 30):
            print(f"    Servos to {angle} degrees")
            for i in range(1, 7):
                robot.set_servo_angle(i, angle)
            time.sleep(1)
        
        robot.brake_all_motors()
        robot.center_all_servos()
        
        print("\nExample complete!")
        
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Always stop everything when done
        robot.stop_all()
        robot.close()
        print("Robot stopped and controllers closed")


if __name__ == "__main__":
    main()
