import RPi.GPIO as GPIO
import time

def setup_servo(pin):
    """Initialize the GPIO for the servo motor."""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(pin, GPIO.OUT)
    pwm = GPIO.PWM(pin, 50)  # 50Hz PWM frequency
    pwm.start(0)
    return pwm

def set_servo_angle(pwm, pin, angle):
    """Move servo to the specified angle (0-180)."""
    if 0 <= angle <= 180:
        duty = (angle / 18) + 2  # Convert angle to duty cycle
        GPIO.output(pin, True)
        pwm.ChangeDutyCycle(duty)
        time.sleep(0.5)
        GPIO.output(pin, False)
        pwm.ChangeDutyCycle(0)  # Stop sending signal
    else:
        print("Invalid angle! Enter between 0-180.")

def cleanup_servo(pwm):
    """Stop the servo and clean up GPIO."""
    pwm.stop()
    GPIO.cleanup()

# Example usage
if __name__ == "__main__":
    servo_pin = 18  # Change as needed
    pwm = setup_servo(servo_pin)

    try:
        while True:
            angle = int(input("Enter angle (0-180): "))
            set_servo_angle(pwm, servo_pin, angle)
    except KeyboardInterrupt:
        print("\nExiting...")

    finally:
        cleanup_servo(pwm)
