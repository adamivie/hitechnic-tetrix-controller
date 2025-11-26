"""
Basic motor control example for HiTechnic DC Motor Controller
"""

import time
import sys
import os

# Add parent directory to path to import the library
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from hitechnic_motor import HiTechnicMotor


def main():
    """Demonstrate basic motor control"""
    
    # Initialize the motor controller
    # Default I2C bus is 1, default address is 0x02
    motor = HiTechnicMotor(bus=1, address=0x02)
    
    try:
        print("HiTechnic Motor Controller - Basic Control Example")
        print("=" * 50)
        
        # Example 1: Run motor 1 forward at 50% power
        print("\n1. Running Motor 1 forward at 50% power for 2 seconds...")
        motor.set_motor1_power(50)
        time.sleep(2)
        motor.brake_motor1()
        time.sleep(1)
        
        # Example 2: Run motor 1 backward at 50% power
        print("2. Running Motor 1 backward at 50% power for 2 seconds...")
        motor.set_motor1_power(-50)
        time.sleep(2)
        motor.brake_motor1()
        time.sleep(1)
        
        # Example 3: Run motor 2 forward
        print("3. Running Motor 2 forward at 75% power for 2 seconds...")
        motor.set_motor2_power(75)
        time.sleep(2)
        motor.brake_motor2()
        time.sleep(1)
        
        # Example 4: Run both motors together
        print("4. Running both motors forward at different speeds for 3 seconds...")
        motor.set_motors(60, 80)  # Motor 1 at 60%, Motor 2 at 80%
        time.sleep(3)
        motor.brake_all()
        time.sleep(1)
        
        # Example 5: Run motors in opposite directions (tank turn)
        print("5. Tank turn - motors in opposite directions for 2 seconds...")
        motor.set_motors(50, -50)  # Motor 1 forward, Motor 2 reverse
        time.sleep(2)
        motor.brake_all()
        
        print("\nExample complete!")
        
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    
    except Exception as e:
        print(f"Error: {e}")
    
    finally:
        # Always stop motors when done
        motor.stop_all()
        motor.close()
        print("Motors stopped and controller closed")


if __name__ == "__main__":
    main()
