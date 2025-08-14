import RPi.GPIO as GPIO
import time
from pymongo import MongoClient

# MongoDB Setup
MONGO_URI = "mongodb+srv://user2005:birthday2005@cluster0.ttucj.mongodb.net/smart_city?retryWrites=true&w=majority&appName=Cluster0"
DB_NAME = "smart_garbage"
COLLECTION_NAME = "data"


# GPIO Pin Assignments for Red, Yellow, and Green LEDs of each road
traffic_lights = {
    "road1": {"red": 17, "yellow": 27, "green": 22},
    "road2": {"red": 5, "yellow": 6, "green": 13},
    "road3": {"red": 19, "yellow": 26, "green": 21}
}

# GPIO Setup
def main():
    GPIO.setwarnings(False)

    GPIO.cleanup()
    GPIO.setmode(GPIO.BCM)
    for road, pins in traffic_lights.items():
        for pin in pins.values():
            GPIO.setup(pin, GPIO.OUT)
            GPIO.output(pin, GPIO.LOW)  # Turn off all LEDs initially

    def get_traffic_signal():
        """Fetch the latest traffic signal data from MongoDB"""
        client = MongoClient(MONGO_URI)
        db = client[DB_NAME]
        collection = db[COLLECTION_NAME]

        latest_signal = collection.find_one(sort=[("timestamp", -1)])  # Get the latest document
        client.close()
        return latest_signal.get("signals") if latest_signal else None

    def update_traffic_lights(signals):
        """Update traffic lights based on the signals fetched from MongoDB"""
        for road, pins in traffic_lights.items():
            GPIO.output(pins["red"], GPIO.HIGH if signals[road]["red"] else GPIO.LOW)
            GPIO.output(pins["yellow"], GPIO.HIGH if signals[road]["yellow"] else GPIO.LOW)
            GPIO.output(pins["green"], GPIO.HIGH if signals[road]["green"] else GPIO.LOW)

    try:
        while True:
            signals = get_traffic_signal()
            if signals:
                update_traffic_lights(signals)
            else:
                print("No data found in MongoDB!")

            time.sleep(1)  # Update every 5 seconds

    except KeyboardInterrupt:
        print("Stopping traffic light system.")
        GPIO.cleanup()  # Reset GPIO settings

#main()