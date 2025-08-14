

import serial

def convert_to_decimal(degrees, direction):
    """Convert NMEA lat/lon to decimal format"""
    deg = int(degrees[:2]) if direction in ['N', 'S'] else int(degrees[:3])
    minutes = float(degrees[2:]) if direction in ['N', 'S'] else float(degrees[3:])
    decimal = deg + (minutes / 60.0)
    return -decimal if direction in ['S', 'W'] else decimal

# Open serial port for SIM808
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=1)  # Adjust the port if necessary

print("Waiting for GPS data...")

while True:
    try:
        line = ser.readline().decode('utf-8', errors='ignore').strip()
        
        
        if line.startswith('$GPGGA') or line.startswith('$GPRMC'):  # Filter NMEA sentences
            data = line.split(',')
            print(data)

            if data[2] and data[4]:  # Ensure we have latitude & longitude
                lat = convert_to_decimal(data[2], data[3])  # Convert latitude
                lon = convert_to_decimal(data[4], data[5])  # Convert longitude

                print(f"Latitude: {lat:.6f}, Longitude: {lon:.6f}")

    except KeyboardInterrupt:
        print("\nStopping GPS script.")
        ser.close()
        break
    except Exception as e:
        print("Error:", e)
