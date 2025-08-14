
import serial
import time
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["timer_db"]
collection = db["timers"]

# Open serial connection to Pico
pico = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)

while True:
    # Fetch the latest timer data from MongoDB
    latest_timer = collection.find_one(sort=[("_id", -1)])

    if latest_timer:
        timer1 = latest_timer["timer1"]  # Minutes
        timer2 = latest_timer["timer2"]  # Seconds
        timer3 = latest_timer["timer3"]  # Milliseconds

        data = f"[{timer1},{timer2},{timer3}]\n"
        pico.write(data.encode())  # Send data to Pico
        print(f"Sent to Pico: {data}")

    time.sleep(1)  # Wait before sending next data
