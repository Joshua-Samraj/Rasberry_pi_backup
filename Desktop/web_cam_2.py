import cv2
from threading import Thread, Lock
import time

class WebcamVideoStream:
    def __init__(self, src=0):
        print("Initializing camera...")
        self.stream = cv2.VideoCapture(src)

        # Check if camera is opened successfully
        if not self.stream.isOpened():
            raise ValueError("Failed to open video source")

        # Attempt to set a known pixel format (MJPG) to avoid V4L2 issues
        self.stream.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

        # Set resolution (optional)
        self.stream.set(3, 640)  # width
        self.stream.set(4, 480)  # height

        # Attempt to grab an initial frame
        (self.grabbed, self.frame) = self.stream.read()
        if not self.grabbed:
            raise ValueError("Failed to grab the first frame")

        self.stopped = False
        self.lock = Lock()
    
    def start(self):
        print("Starting video stream thread...")
        self.thread = Thread(target=self.update, args=(), daemon=True)
        self.thread.start()
        return self
    
    def update(self):
        print("Reading frames...")
        while not self.stopped:
            grabbed, frame = self.stream.read()
            if not grabbed:
                print("Frame grab failed, stopping stream.")
                self.stop()
                break
            
            # Update the frame inside the lock to avoid race conditions
            with self.lock:
                self.frame = frame
    
    def read(self):
        # Return a copy of the frame to avoid issues with threading
        with self.lock:
            return self.frame.copy() if self.frame is not None else None
    
    def stop(self):
        self.stopped = True
        self.thread.join()  # Ensure the thread stops cleanly
        self.stream.release()  # Release the camera resource
        print("Video stream stopped.")

