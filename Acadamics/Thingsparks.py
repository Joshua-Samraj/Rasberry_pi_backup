import RPi.GPIO as GPIO
import time
import requests

# ThingSpeak settings
API_KEY = "EZFTYEJE03LAM1Y8"
URL = "https://api.thingspeak.com/update"

# GPIO setup
GPIO.setmode(GPIO.BCM)

# Ultrasonic pins
TRIG = 23
ECHO = 24

GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

def get_distance():
    # Send trigger pulse
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    # Wait for echo start
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()

    # Wait for echo end
    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    # Calculate distance (speed of sound = 34300 cm/s)
    pulse_duration = pulse_end - pulse_start
    distance = pulse_duration * 17150
    return round(distance, 2)

try:
    while True:
        distance = get_distance()
        print(f"Distance: {distance} cm")

        # Send to ThingSpeak
        response = requests.get(URL, params={
            "api_key": API_KEY,
            "field1": distance
        })
        #print("Response:", response.text)

        time.sleep(1)  # ThingSpeak minimum delay

except KeyboardInterrupt:
    print("Exiting program...")
    GPIO.cleanup()
