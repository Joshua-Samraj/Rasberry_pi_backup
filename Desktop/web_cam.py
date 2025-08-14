
import cv2
from threading import Thread, Lock
import time

class WebcamVideoStream:
    def __init__(self, src=0, width=1280, height=720):
        print("Initializing camera...")
        self.stream = cv2.VideoCapture(src)
        if not self.stream.isOpened():
            raise ValueError("Failed to open video source")

        # Set video resolution
        self.stream.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.stream.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

        (self.grabbed, self.frame) = self.stream.read()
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
            
            with self.lock:
                self.frame = frame
    
    def read(self):
        with self.lock:
            return self.frame.copy() if self.frame is not None else None
    
    def stop(self):
        self.stopped = True
        self.thread.join()
        self.stream.release()
        print("Video stream stopped.")

# Example Usage:
if __name__ == "__main__":
    vs = WebcamVideoStream(src=0, width=1920, height=1080).start()  # Set resolution
    time.sleep(2)  # Allow camera to initialize

    while True:
        frame = vs.read()
        if frame is None:
            break
        
        cv2.imshow("Webcam Stream", frame)
        
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    vs.stop()
    cv2.destroyAllWindows()
