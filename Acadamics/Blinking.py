import RPi.GPIO as GPIO

import time

GPIO.setmode(GPIO.BCM)
GPIO.setup(17,GPIO.OUT)


while True:
    GPIO.output(17,True)
    print("On")
    time.sleep(2)
    GPIO.output(17,False)
    print("Off")
    time.sleep(2)