import cv2
from pyzbar.pyzbar import decode
import numpy as np
# Initialize webcam
cap = cv2.VideoCapture(0)

print("📸 Scanning QR Code... Press 'q' to exit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Decode QR codes in the frame
    detected_barcodes = decode(frame)
    for barcode in detected_barcodes:
        data = barcode.data.decode("utf-8")  # Extract QR data

        if data == "Bio Waste Bin":
            message = "✅ Verified: Bio Waste Bin"
            color = (0, 255, 0)  # Green color for Bio Waste
            print(f"✅ Verified: Bio Waste Bin")
        elif data == "Non-Bio Waste Bin":
            message = "✅ Verified: Non-Bio Waste Bin"
            color = (0, 0, 255)  # Red color for Non-Bio Waste
            print(f"✅ Verified: Non-Bio Waste Bin")
        else:
            message = "❌ Unrecognized QR Code!"
            color = (255, 0, 0)  # Blue for unknown QR codes
            print(f"❌ Unrecognized QR Code!")

        # Draw rectangle around QR code
        points = barcode.polygon
        if len(points) == 4:
            pts = [(point.x, point.y) for point in points]
            cv2.polylines(frame, [np.array(pts, dtype=np.int32)], True, color, 3)

        # Display verification message
        cv2.putText(frame, message, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.imshow("QR Code Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
