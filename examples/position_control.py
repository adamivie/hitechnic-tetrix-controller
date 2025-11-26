"""
Position control example using encoder feedback
Demonstrates simple position-based motor control
"""

import time
import sys
import os

# Add parent directory to path to import the library
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from hitechnic_motor import HiTechnicMotor


def move_to_position(motor, motor_num, target_position, power=50, timeout=10):
    """
    Move motor to a target encoder position
    
    Args:
        motor: HiTechnicMotor instance
        motor_num: Motor number (1 or 2)
        target_position: Target encoder count
        power: Motor power (0-100)
        timeout: Maximum time to wait (seconds)
    
    Returns:
        True if target reached, False if timeout
    """
    tolerance = 50  # Acceptable error in encoder counts
    
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        # Get current position
        if motor_num == 1:
            current_pos = motor.get_encoder1()
        else:
            current_pos = motor.get_encoder2()
        
        # Calculate error
        error = target_position - current_pos
        
        # Check if we've reached the target
        if abs(error) < tolerance:
            if motor_num == 1:
                motor.brake_motor1()
            else:
                motor.brake_motor2()
            return True
        
        # Determine direction and set power
        if error > 0:
            # Need to move forward
            motor_power = power
        else:
            # Need to move backward
            motor_power = -power
        
        # Set motor power
        if motor_num == 1:
            motor.set_motor1_power(motor_power)
        else:
            motor.set_motor2_power(motor_power)
        
        time.sleep(0.05)
    
    # Timeout - stop motor
    if motor_num == 1:
        motor.brake_motor1()
    else:
        motor.brake_motor2()
    
    return False


def main():
    """Demonstrate position control"""
    
    # Initialize the motor controller
    motor = HiTechnicMotor(bus=1, address=0x02)
    
    try:
        print("HiTechnic Motor Controller - Position Control Example")
        print("=" * 50)
        
        # Reset encoders
        print("\nResetting encoders...")
        motor.reset_encoders()
        time.sleep(0.5)
        
        # Move motor 1 to position 1000
        print("\nMoving Motor 1 to position 1000...")
        if move_to_position(motor, 1, 1000, power=60):
            pos = motor.get_encoder1()
            print(f"Success! Final position: {pos}")
        else:
            print("Timeout - target not reached")
        
        time.sleep(1)
        
        # Move motor 1 back to position 0
        print("\nMoving Motor 1 back to position 0...")
        if move_to_position(motor, 1, 0, power=60):
            pos = motor.get_encoder1()
            print(f"Success! Final position: {pos}")
        else:
            print("Timeout - target not reached")
        
        time.sleep(1)
        
        # Move motor 1 to position 2000
        print("\nMoving Motor 1 to position 2000...")
        if move_to_position(motor, 1, 2000, power=70):
            pos = motor.get_encoder1()
            print(f"Success! Final position: {pos}")
        else:
            print("Timeout - target not reached")
        
        time.sleep(1)
        
        # Move motor 1 to position 500
        print("\nMoving Motor 1 to position 500...")
        if move_to_position(motor, 1, 500, power=70):
            pos = motor.get_encoder1()
            print(f"Success! Final position: {pos}")
        else:
            print("Timeout - target not reached")
        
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
