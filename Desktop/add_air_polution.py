from pymongo import MongoClient
import time

# MongoDB Connection
client = MongoClient("mongodb+srv://user2005:birthday2005@cluster0.ttucj.mongodb.net/smart_city?retryWrites=true&w=majority&appName=Cluster0")
db = client["smart_city"]
collection = db["traffics"]

def update_air_pollution_data(air_pollution_value):
    
    data = {
        "airQuality": air_pollution_value,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

        # Update the existing document where placeName = "Downtown Crossing"
    result = collection.update_one(
        {"placeName": "Downtown Crossing"},  # Filter to find the document
        {"$set": data},  # Update only the air pollution data
        upsert=True  # If the document does not exist, create it
    )

    if result.matched_count > 0:
        print(f"Updated Air Pollution Data: {data}")
    else:
        print(f"Inserted New Air Pollution Data: {data}")

    time.sleep(0.1)  # Send data every 1 second


