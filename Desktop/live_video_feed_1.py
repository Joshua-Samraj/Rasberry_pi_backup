import cv2
import sys
from flask import Flask, render_template, Response
from web_cam_2 import WebcamVideoStream
from flask_basicauth import BasicAuth
import time
import threading
from kill_task import kill_port_5000
import RPi.GPIO as GPIO
import time
from pymongo import MongoClient
from traffic_controll import main

app = Flask(__name__, template_folder='/home/pi/Desktop/templates')

last_epoch = 0

# Store the video stream instances for each user (if necessary)
user_video_streams = {}

# This route is for the main page where you'll load the video stream
@app.route('/')
def index():
    return render_template('index.html')

# This is the generator function that serves the video stream
def gen(camera):
    while True:
        if camera.stopped:
            break
        frame = camera.read()
        try:
            ret, jpeg = cv2.imencode('.jpg', frame)
        except cv2.error as e:
            print("Error encoding frame:", e)

        if jpeg is not None:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n\r\n')
        else:
            print("frame is none")

# Route for the video stream for device 1
@app.route('/video_feed/Downtown_5000')
def video_feed_5000():
    # Start a new stream for this user if one doesn't exist
    if 'Downtown_5000' not in user_video_streams:
        user_video_streams['Downtown_5000'] = WebcamVideoStream().start()
    
    return Response(gen(user_video_streams['Downtown_5000']),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

# Route for the video stream for device 2
@app.route('/video_feed/Downtown')
def video_feed_5001():
    # Start a new stream for this user if one doesn't exist
    if 'Downtown' not in user_video_streams:
        user_video_streams['Downtown'] = WebcamVideoStream().start()
    
    return Response(gen(user_video_streams['Downtown']),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

# Function to run the Flask app on port 5000
def run_app_5000():
    try:
        app.run(host='0.0.0.0', port=5000, debug=True, threaded=True, use_reloader=False)  # Disable reloader
    except OSError as e:
        print("Error:", e)
        kill_port_5000()  # Custom function to kill the port if needed

# Function to run the Flask app on port 5001
def run_app_5001():
    try:
        app.run(host='0.0.0.0', port=5001, debug=True, threaded=True, use_reloader=False)  # Disable reloader
    except OSError as e:
        print("Error:", e)
        kill_port_5000()  # Custom function to kill the port if needed

# Main method to run both apps
if __name__ == '__main__':
    # Run both apps on separate threads
    thread1 = threading.Thread(target=run_app_5000)
    thread2 = threading.Thread(target=run_app_5001)
    thread_traffic = threading.Thread(target=main)

    # Start both threads
    thread1.start()
    thread2.start()
    thread_traffic.start()

    # Join threads to keep the main program running
    thread1.join()
    thread2.join()
    thread_traffic.join()
