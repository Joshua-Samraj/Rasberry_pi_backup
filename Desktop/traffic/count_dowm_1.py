#!/usr/bin/env python
# -*- coding: utf-8 -*-

# https://raspberrytips.nl

import sys
import time
import datetime
import RPi.GPIO as GPIO
import tm1637

import RPi.GPIO as GPIO
import time
import math

# Set up GPIO
GPIO.setwarnings(False)  # Disable warnings
GPIO.setmode(GPIO.BCM)  # Set the pin numbering system

# Now, use GPIO in your code as intended
GPIO.setup(self.__Clkpin, GPIO.OUT)  # Set the clock pin as output
GPIO.setup(self.__Datapin, GPIO.OUT)  # Set the data pin as output

#CLK -> GPGPIO23 (Pin 16)
#Di0 -> GPGPIO24 (Pin 18)

Display = tm1637.TM1637(20,21,1.0)

Display.Clear()
  # Sets the data pin (DGPIO) as an output


while(True):
   now = datetime.datetime.now()
   hour = now.hour
   minute = now.minute
   second = now.second
   currenttime = [ int(hour / 10), hour % 10, int(minute / 10), minute % 10 ]

   Display.Show(currenttime)
   Display.ShowDoublepoint(second % 2)

   time.sleep(1)