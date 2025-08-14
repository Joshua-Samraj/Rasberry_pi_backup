from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb+srv://user2005:birthday2005@cluster0.ttucj.mongodb.net/smart_city?retryWrites=true&w=majority&appName=Cluster0")  
db = client["smart_garbage"]
collection = db["data"]

# Fetch the latest updated document (assuming a "timestamp" field)
latest_data = collection.find_one(sort=[("timestamp", -1)])
while True:
# Print the latest data
    if latest_data:
        print("Latest Data:", latest_data)
    else:
        print("No data found.")

# Close connection
client.close()
