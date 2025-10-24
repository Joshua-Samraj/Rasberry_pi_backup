import requests
import time
import random

# Replace with your Blynk Device Token
BLYNK_AUTH_TOKEN = "5Mn985BdnIQqYUKLbrY31j6FvEvrzbfh"

# Blynk cloud API base URL
BASE_URL = f"https://blynk.cloud/external/api/update?token={BLYNK_AUTH_TOKEN}"

while True:
    # Simulated sensor data
    temperature = round(random.uniform(20, 30), 2)
    humidity = round(random.uniform(40, 60), 2)

    # Send data to Blynk virtual pins
    try:
        # Update temperature at V0
        response1 = requests.get(f"{BASE_URL}&V0={temperature}")
        # Update humidity at V1
        response2 = requests.get(f"{BASE_URL}&V1={humidity}")

        print(f"Temperature={temperature}, Humidity={humidity}")
        print("Blynk Response:", response1.text, response2.text)

    except Exception as e:
        print("Error:", e)

    time.sleep(5)  # update every 5 seconds
