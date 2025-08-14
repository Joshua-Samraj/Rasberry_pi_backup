import serial

# Define serial port and baud ra
ser = serial.Serial('/dev/ttyS0', 9600, timeout=1)


print("Receiving data from Raspberry Pi Pico...")

while True:
    try:
        data = ser.readline().decode('utf-8').strip()  # Read and decode data
        if data:
            print(f"Received PPM: {data}")  # Display received data
    except Exception as e:
        print(f"Error: {e}")
