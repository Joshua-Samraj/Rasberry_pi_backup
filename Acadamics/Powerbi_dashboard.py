import requests
import time
import random
from datetime import datetime

# Power BI streaming dataset push URL
POWER_BI_URL = "https://api.powerbi.com/beta/6c94e077-929a-46b2-a642-8763ee68726c/datasets/53a9f070-4f16-466b-94e0-794fc109898a/rows?experience=power-bi&key=RCjQD3Dh9W%2B6WbvUCUjGZe8Ye4P4KUmOQrsFY5sfNVqs34YZ%2BQd7gk3a5YhoUxwf5Rvv8yYSFI1IcBizVwfMIg%3D%3D"

while True:
    # Example: simulate sensor readings
    temperature = round(random.uniform(20, 30), 2)
    humidity = round(random.uniform(40, 60), 2)

    # Data format must be a list of dictionaries
    data = [{
        "temperature": temperature,
        "humidity": humidity,
        "time": datetime.utcnow().isoformat(),
        "Min_tem" :0,
        "Max_tem" :35,
        "Min_hum" :0,
        "Max_hum" :65
    }]
    


    # Send to Power BI
    response = requests.post(POWER_BI_URL, json=data)
    print(f"Status: {response.status_code}, Sent: {data}")

    time.sleep(1)  # send every 5 seconds
