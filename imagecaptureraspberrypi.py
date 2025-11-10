from picamera2 import Picamera2, Preview
import cv2
import time

def capture_pi_camera():
    # Initialize camera
    picam2 = Picamera2()
    
    # Configure preview settings (640x480 is lightweight, you can adjust)
    config = picam2.create_preview_configuration(main={"size": (640, 480)})
    picam2.configure(config)
    
    # Start camera
    picam2.start()
    time.sleep(2)  # allow camera to warm up

    while True:
        # Capture frame
        frame = picam2.capture_array()

        # Show frame
        cv2.imshow("Raspberry Pi Camera", frame)

        # Press 'q' to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    picam2.stop()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    capture_pi_camera()
