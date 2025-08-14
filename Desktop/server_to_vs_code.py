from flask import Flask, Response
import cv2

app = Flask(__name__)

# For a USB webcam
camera = cv2.VideoCapture(0)

# For Raspberry Pi Camera Module
# from picamera2 import Picamera2
# camera = Picamera2()
# camera.configure(camera.create_preview_configuration())
# camera.start()

def generate_frames():
    while True:
        success, frame = camera.read()
        if not success:
            break
        else:
            _, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/')
def index():
    return "Raspberry Pi Camera Streaming - View at /video_feed"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
