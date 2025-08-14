import RPi.GPIO as GPIO
import time
from pymongo import MongoClient
import threading
import tm1637

# Setup TM1637 Displays for three roads
tm_road1 = tm1637.TM1637(clk=17, dio=27)
tm_road2 = tm1637.TM1637(clk=22, dio=23)
tm_road3 = tm1637.TM1637(clk=24, dio=25)

# MongoDB Connection
client = MongoClient("mongodb+srv://user2005:birthday2005@cluster0.ttucj.mongodb.net/smart_city?retryWrites=true&w=majority&appName=Cluster0")  
db = client["smart_garbage"]
collection = db["data"]

def fetch_latest_data():
    """Fetch the latest traffic signal data from MongoDB."""
    latest_entry = collection.find_one({"placeName": "Downtown Crossing"})  
    return latest_entry if latest_entry else None

def update_display():
    """Fetch latest time data and update three TM1637 displays."""
    while True:
        data = fetch_latest_data()
        if data:
            # Extract required fields safely
            road1_time = int(data.get("signals", {}).get("road1", {}).get("time", {}).get("road_1_time", 5))
            road2_time = int(data.get("signals", {}).get("road2", {}).get("time", {}).get("road_2_time", 5))
            road3_time = int(data.get("signals", {}).get("road3", {}).get("time", {}).get("road_3_time", 5))

            # Print details
            print(f"Road1 Time: {road1_time}s, Road2 Time: {road2_time}s, Road3 Time: {road3_time}s")

            # **Clear and update the displays**
            tm_road1.show("    ")  # Blank screen
            tm_road2.show("    ")
            tm_road3.show("    ")
            time.sleep(0.2)  # Small delay before updating

            tm_road1.show(f"{road1_time:02d}")  # Format as two-digit number
            tm_road2.show(f"{road2_time:02d}")
            tm_road3.show(f"{road3_time:02d}")
        else:
            print("No data found or missing keys in MongoDB.")
            tm_road1.show("Err")
            tm_road2.show("Err")
            tm_road3.show("Err")
        
        time.sleep(1)  # Update every 5 seconds

try:
    thread_display = threading.Thread(target=update_display, daemon=True)

    # Start thread
    thread_display.start()

    while True:
        time.sleep(1)  # Keep the main thread running

except KeyboardInterrupt:
    GPIO.cleanup()
    client.close()
