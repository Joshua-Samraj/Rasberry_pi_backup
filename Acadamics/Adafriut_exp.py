import time
import board
import adafruit_dht
from Adafruit_IO import Client
import random
# Replace with your Adafruit IO credentials
AIO_USER = "Joshua_2306"
AIO_KEY  = "aio_KkGT505iqQicx3MknVYTRWiZkFix"

# Connect to Adafruit IO
aio = Client(AIO_USER, AIO_KEY)

# Setup DHT11 on GPIO4
dhtDevice = adafruit_dht.DHT11(board.D4)

print("Sending DHT11 data to Adafruit IO... Press Ctrl+C to stop.")

while True:
    try:
        # Read values
        #temperature = dhtDevice.temperature
        #humidity = dhtDevice.humidity
        temperature = random.randint(20,35)
        humidity = random.randint(30,80)

        if temperature is not None and humidity is not None:
            # Send to Adafruit IO
            aio.send("temperature", temperature)
            aio.send("humidity", humidity)
            print(f"Sent -> Temp: {temperature}°C  Humidity: {humidity}%")
        else:
            print("Sensor returned None, skipping...")

    except Exception as e:
        print("Error:", e)

    time.sleep(10)  # send every 10 seconds
