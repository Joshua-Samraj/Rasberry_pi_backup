from servo_h import setup_servo, set_servo_angle, cleanup_servo
import time

def move_servo_sequence(pin,angle):
    pwm = setup_servo(pin)
    """Function to move the servo through a predefined sequence."""
    try:
        print("Moving to %d",angle)
        set_servo_angle(pwm, pin,angle)
        time.sleep(5)
        set_servo_angle(pwm, pin,0)
        
        

    except KeyboardInterrupt:
        print("\nExiting...")

if __name__ == "__main__":
    servo_pin = 18  # Define the servo pin
      # Initialize the servo

    move_servo_sequence(pwm,18,0)  # Call the function to move the servo

    cleanup_servo(pwm)  # Cleanup GPIO before exiting
