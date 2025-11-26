"""
Encoder reading example for HiTechnic DC Motor Controller
Demonstrates reading encoder values while motors are running
"""

import time
import sys
import os

# Add parent directory to path to import the library
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from hitechnic_motor import HiTechnicMotor


def main():
    """Demonstrate encoder reading"""
    
    # Initialize the motor controller
    motor = HiTechnicMotor(bus=1, address=0x02)
    
    try:
        print("HiTechnic Motor Controller - Encoder Example")
        print("=" * 50)
        
        # Reset encoders to start from zero
        print("\nResetting encoders...")
        motor.reset_encoders()
        time.sleep(0.5)
        
        # Read initial encoder values
        enc1 = motor.get_encoder1()
        enc2 = motor.get_encoder2()
        print(f"Initial encoder values: Motor1={enc1}, Motor2={enc2}")
        
        # Run motor 1 forward and monitor encoder
        print("\nRunning Motor 1 forward at 50% power...")
        print("Encoder readings (Motor 1, Motor 2):")
        
        motor.set_motor1_power(50)
        
        start_time = time.time()
        while time.time() - start_time < 5:
            enc1 = motor.get_encoder1()
            enc2 = motor.get_encoder2()
            print(f"  {enc1:6d}, {enc2:6d}")
            time.sleep(0.2)
        
        motor.brake_motor1()
        time.sleep(1)
        
        # Final encoder reading
        enc1_final = motor.get_encoder1()
        enc2_final = motor.get_encoder2()
        print(f"\nFinal encoder values: Motor1={enc1_final}, Motor2={enc2_final}")
        print(f"Motor 1 traveled: {enc1_final} encoder counts")
        
        # Run both motors and compare encoder counts
        print("\n\nRunning both motors at 60% power...")
        motor.reset_encoders()
        motor.set_motors(60, 60)
        
        print("Encoder readings (Motor 1, Motor 2):")
        start_time = time.time()
        while time.time() - start_time < 5:
            enc1 = motor.get_encoder1()
            enc2 = motor.get_encoder2()
            print(f"  {enc1:6d}, {enc2:6d}")
            time.sleep(0.2)
        
        motor.brake_all()
        
        enc1_final = motor.get_encoder1()
        enc2_final = motor.get_encoder2()
        print(f"\nFinal encoder values:")
        print(f"  Motor 1: {enc1_final} counts")
        print(f"  Motor 2: {enc2_final} counts")
        print(f"  Difference: {abs(enc1_final - enc2_final)} counts")
        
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
