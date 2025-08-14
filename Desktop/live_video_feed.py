import cv2
import sys
from flask import Flask, render_template, Response
from web_cam import WebcamVideoStream
from flask_basicauth import BasicAuth
import time
import threading
from kill_task import kill_port_5000

app = Flask(__name__)
app.config['BASIC_AUTH_USERNAME'] = 'pi'
app.config['BASIC_AUTH_PASSWORD'] = 'pi'
app.config['BASIC_AUTH_FORCE'] = True

basic_auth = BasicAuth(app)

@app.route('/')
@basic_auth.required
def index():
    return render_template('index.html')

def gen(camera):
    while True:
        if camera.stopped:
            break
        frame = camera.read()
        try:
            ret, jpeg = cv2.imencode('.jpg', frame)
            if not ret:
                print("Frame encoding failed, skipping frame...")
                continue
        except cv2.error as e:
            print("OpenCV error:", e)
            break
        
        if jpeg is not None:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n\r\n')
        else:
            print("Frame is None, skipping frame...")

@app.route('/video_feed')
def video_feed():
    return Response(gen(WebcamVideoStream().start()),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    try:
        app.run(host='0.0.0.0', debug=True, threaded=True)
    except OSError as e:
        print("Error detected:", e)
        kill_port_5000()
