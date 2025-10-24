from flask import Flask, render_template, redirect, url_for
import RPi.GPIO as GPIO

# GPIO setup
GPIO.setmode(GPIO.BCM)
LED_PINS = {"led1": 17, "led2": 27, "led3": 22}
led_states = {"led1": False, "led2": False, "led3": False}

for pin in LED_PINS.values():
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, GPIO.LOW)

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", states=led_states)

@app.route("/toggle/<led>")
def toggle_led(led):
    if led in LED_PINS:
        led_states[led] = not led_states[led]
        GPIO.output(LED_PINS[led], GPIO.HIGH if led_states[led] else GPIO.LOW)
    return redirect(url_for('index'))

if __name__ == "__main__":
    try:
        app.run(host="0.0.0.0", port=5000)
    except KeyboardInterrupt:
        GPIO.cleanup()
