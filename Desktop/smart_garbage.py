import cv2
from pyzbar.pyzbar import decode
import numpy as np
from pymongo import MongoClient
from datetime import datetime, timedelta
from servo_try import move_servo_sequence
import time
import threading
from mqtt_sensor import check_air_pollution
# MongoDB Setup
client = MongoClient("mongodb+srv://user2005:birthday2005@cluster0.ttucj.mongodb.net/smart_city?retryWrites=true&w=majority&appName=Cluster0")  
db = client["smart_city"]
collection = db["wasteboxes"]

# Initialize Webcam
cap = cv2.VideoCapture(0)

print("Scanning QR Code... Press 'q' to exit.")
def auto_send():
    pin = 27
    update_mongo("air quallity", bio_count, non_bio_count)
    print("data was update")
    
    
    
    
def get_last_counts():
    last_entry = collection.find_one(sort=[("timestamp", -1)])
    return (last_entry.get("biodegradable", 0), last_entry.get("nonBiodigradable", 0)) if last_entry else (0, 0)

def update_mongo(qr_data, bio_count, non_bio_count):
    MQ135_PIN = 27
    air_pollution = check_air_pollution(MQ135_PIN)
    data_entry = {
        "placeName": "Tech Park",
        "location": "Sector 15",
        "airPollution": air_pollution,
        "biodegradable": bio_count,
        "nonBiodegradable": non_bio_count,
        "biofillLevel": 90,
        "nonbiofillLevel": 10,
        "timestamp": datetime.now()
    }
    collection.update_one({"placeName": "Tech Park", "location": "Sector 15"}, {"$set": data_entry}, upsert=True)
    print("Data updated in MongoDB:", data_entry)

bio_count, non_bio_count = get_last_counts()
print(f"Last Recorded Counts: Bio = {bio_count}, Non-Bio = {non_bio_count}")

last_scan_time = {}  # Store last scan time of QR codes
scan_cooldown = timedelta(seconds=3)  # Cooldown period

loading_active = False
loading_angle = 0  # Angle for rotating animation

while True:
    ret, frame = cap.read()
    if not ret:
        break

    detected_barcodes = decode(frame)
    for barcode in detected_barcodes:
        data = barcode.data.decode("utf-8")
        current_time = datetime.now()

        # Check if QR was scanned recently
        if data in last_scan_time and current_time - last_scan_time[data] < scan_cooldown:
            loading_active = True  # Show loading animation
        else:
            
            loading_active = False
            last_scan_time[data] = current_time  # Update last scanned time
            message, color = "Unrecognized QR Code!", (255, 0, 0)

            if data == "Bio Waste Bin":
                bio_count += 1
                servo_pin = 18
                bio_threading = threading.Thread(target = move_servo_sequence ,args = (servo_pin,180))
                bio_threading.start()
                update_mongo(data, bio_count, non_bio_count)
                
        
                
                
                continue  # Skip further processing

            elif data == "Non-Bio Waste Bin":
                message, color = "Verified: Non-Bio Waste Bin", (0, 0, 255)
                non_bio_count += 1
                servo_pin_NB = 17
                Non_bio_threading = threading.Thread(target = move_servo_sequence ,args = (servo_pin_NB,180))
                Non_bio_threading.start()
                update_mongo(data, bio_count, non_bio_count)

            

            points = barcode.polygon
            if len(points) == 4:
                pts = [(point.x, point.y) for point in points]
                cv2.polylines(frame, [np.array(pts, dtype=np.int32)], True, color, 3)

            cv2.putText(frame, message, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)


    cv2.imshow("QR Code Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

print(f"Final Counts - Bio Waste: {bio_count}, Non-Bio Waste: {non_bio_count}")
update_mongo("Final Count", bio_count, non_bio_count)
print("Final Data updated in MongoDB!")