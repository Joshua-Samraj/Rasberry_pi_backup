import RPi.GPIO as GPIO
import time

# GPIO pin setup
RED = 17
YELLOW = 27
GREEN = 22

GPIO.setmode(GPIO.BCM)
GPIO.setup(RED, GPIO.OUT)
GPIO.setup(YELLOW, GPIO.OUT)
GPIO.setup(GREEN, GPIO.OUT)

def turn_off_all():
    GPIO.output(RED, False)
    GPIO.output(YELLOW, False)
    GPIO.output(GREEN, False)
    time.sleep(2)

def traffic_light_cycle():
    while True:
        # Red light
        GPIO.output(RED, True)
        time.sleep(2)
        GPIO.output(RED, False)

        # Green light
        GPIO.output(GREEN, True)
        time.sleep(2)
        GPIO.output(GREEN, False)

        # Yellow light
        GPIO.output(YELLOW, True)
        time.sleep(1)
        GPIO.output(YELLOW, False)

try:
    turn_off_all()
    traffic_light_cycle()
except KeyboardInterrupt:
    print("Exiting program...")
finally:
    turn_off_all()
    GPIO.cleanup()
