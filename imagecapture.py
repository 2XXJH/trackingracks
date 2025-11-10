import cv2

def capture_camera(source=0):
    """
    Capture frames from a camera.
    
    Args:
        source: int for USB cam index (0,1,2...),
                or string URL for IP camera (e.g., 'http://192.168.1.10:8080/video').
    """
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("❌ Could not open camera")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print("⚠️ Failed to grab frame")
            break

        # Display live video window
        cv2.imshow("Robot Camera", frame)

        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    # Example 1: USB camera
    capture_camera(0)  
    
    # Example 2: IP camera (uncomment and replace URL)
    # capture_camera("http://192.168.1.10:8080/video")
    # capture_camera("rtsp://username:password@192.168.1.10:554/stream")
