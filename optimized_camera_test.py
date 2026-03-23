import cv2
import time

def test_optimized_camera_open():
    print("Testing optimized camera initialization...")
    
    # Record start time
    start_time = time.time()
    
    # Initialize camera with optimized settings
    print("Opening camera with optimized settings...")
    cap = cv2.VideoCapture(0)
    
    # Apply optimized settings
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    # Check if camera opened
    if cap.isOpened():
        # Try to read a frame
        ret, frame = cap.read()
        if ret:
            # Record time taken
            end_time = time.time()
            elapsed = end_time - start_time
            
            print(f"Camera opened successfully in {elapsed:.2f} seconds")
            print(f"Frame dimensions: {frame.shape}")
            
            # Save test image
            cv2.imwrite("optimized_test.jpg", frame)
            print("Saved test image to optimized_test.jpg")
        else:
            print("Failed to read frame")
    else:
        print("Failed to open camera")
    
    # Release camera
    if cap.isOpened():
        cap.release()
        print("Camera released")

if __name__ == "__main__":
    test_optimized_camera_open()
