import RPi.GPIO as GPIO
import time
import threading
from pymongo import MongoClient
from live_video_feed_1 import run_app_5000, run_app_5001
import tm1637
from mqtt_sensor import air_pollution

tm = tm1637.TM1637(clk=17, dio=27)

# MongoDB Connection
client = MongoClient("mongodb+srv://user2005:birthday2005@cluster0.ttucj.mongodb.net/smart_city?retryWrites=true&w=majority&appName=Cluster0")  
db = client["smart_city"]
collection = db["traffics"]

# Define GPIO pins for each road
roads = {
    "road1": {"red": 2, "yellow": 3, "green": 4},
    "road2": {"red": 5, "yellow": 6, "green": 7},
    "road3": {"red": 8, "yellow": 9, "green": 10},
}

# Setup GPIO mode
GPIO.setmode(GPIO.BCM)

# Setup GPIO pins
for road in roads.values():
    for pin in road.values():
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.LOW)

def fetch_latest_data():
    """Fetch the latest traffic signal data from MongoDB."""
    
    latest_entry = collection.find_one({"placeName": "Downtown Crossing"}) 
    if latest_entry:
        return latest_entry
    return None

def set_traffic_lights():
    """Controls traffic lights based on MongoDB data."""
    while True:
        data = fetch_latest_data()
        if data:
            
            for road, lights in data["signals"].items():
                GPIO.output(roads[road]["red"], GPIO.HIGH if lights["red"] else GPIO.LOW)
                GPIO.output(roads[road]["yellow"], GPIO.HIGH if lights["yellow"] else GPIO.LOW)
                GPIO.output(roads[road]["green"], GPIO.HIGH if lights["green"] else GPIO.LOW)

                #delay = lights["time"].get(f"{road}_time", 5)  # Default delay to 5 seconds if key missing
                #print(f"{road} - Red: {lights['red']}, Yellow: {lights['yellow']}, Green: {lights['green']}, Delay: {delay}s")
                time.sleep(1)
        else:
            print("No data found in MongoDB. Retrying in 5 seconds...")
            time.sleep(5)

try:
    thread_traffic = threading.Thread(target=set_traffic_lights)
    thread1 = threading.Thread(target=run_app_5000)
    thread2 = threading.Thread(target=run_app_5001)
    thread3 = threading.Thread(target=air_pollution)
    

    # Start threads
    thread1.start()
    thread2.start()
    thread_traffic.start()
    thread3.start()

    # Join threads to keep the main program running
    thread1.join()
    thread2.join()
    thread_traffic.join()
    thread3.join()
except KeyboardInterrupt:
    GPIO.cleanup()
    client.close()
