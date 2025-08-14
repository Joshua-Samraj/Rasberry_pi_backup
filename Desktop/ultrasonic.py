import RPi.GPIO as GPIO
import time

# Define GPIO pins
TRIG = 26
ECHO = 19

# Setup GPIO mode
GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

def measure_distance():
    # Send a 10µs pulse to TRIG
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    # Wait for the ECHO signal to go HIGH
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()

    # Wait for the ECHO signal to go LOW
    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    # Calculate pulse duration
    pulse_duration = pulse_end - pulse_start

    # Convert to distance (speed of sound = 34300 cm/s)
    distance = (pulse_duration * 34300) / 2

    return round(distance, 2)

try:
    while True:
        dist = measure_distance()
        print(f"Distance: {dist} cm")
        time.sleep(1)  # Wait before the next reading

except KeyboardInterrupt:
    print("\nExiting...")
    GPIO.cleanup()  # Clean up GPIO settings
