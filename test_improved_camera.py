import cv2
import time

def test_improved_camera():
    print("Testing improved camera initialization...")
    
    # Initialize variables
    cap = None
    
    try:
        # Release any existing camera first
        if cap is not None:
            cap.release()
            print("Released existing camera")
            time.sleep(0.5)
        
        # Try initializing with CAP_ANY
        print("Trying with cv2.CAP_ANY...")
        cap = cv2.VideoCapture(0, cv2.CAP_ANY)
        time.sleep(1.5)
        
        if not cap.isOpened():
            print("Failed with CAP_ANY, trying default...")
            cap.release()
            time.sleep(0.5)
            
            # Try default initialization
            cap = cv2.VideoCapture(0)
            time.sleep(1)
        
        # Check if camera opened successfully
        if cap.isOpened():
            print("Camera opened successfully!")
            
            # Try to read a frame
            ret, frame = cap.read()
            if ret:
                print(f"Successfully read frame, dimensions: {frame.shape}")
                # Save a test image
                cv2.imwrite("improved_camera_test.jpg", frame)
                print("Saved test image to improved_camera_test.jpg")
            else:
                print("Failed to read frame")
        else:
            print("Failed to open camera with all methods")
    
    except Exception as e:
        print(f"Error during camera test: {e}")
    
    finally:
        # Always release the camera
        if cap is not None and cap.isOpened():
            cap.release()
            print("Camera released")

if __name__ == "__main__":
    test_improved_camera()
