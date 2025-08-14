import serial
from add_air_polution import update_air_pollution_data
# Open USB Serial Port (Adjust the port if needed)
ser = serial.Serial('/dev/ttyACM0', 115200, timeout=1)

def air_pollution():
    while True:
        ser = serial.Serial('/dev/ttyACM0', 115200, timeout=1)
        ppm_data = ser.readline().decode().strip()  # Read and decode data
        if ppm_data:
        
            print(f"PPM: {ppm_data}")  # Print received PPM value
            update_air_pollution_data(ppm_data)
            
