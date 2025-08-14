import tm1637
import time

Display = tm1637.TM1637(clk=20, dio=21)

# Clear display by showing an empty string
Display.show([0000])  # This clears the display
Display.SetBrightness(1)

while True:
    # Your display logic here
    time.sleep(1)
