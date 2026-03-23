import cv2
import time

def test_camera():
    print("Starting camera test...")
    
    # Try different camera indices
    for camera_index in range(3):  # Try indices 0, 1, and 2
        print(f"\nTesting camera index: {camera_index}")
        cap = cv2.VideoCapture(camera_index)
        
        # Check if camera opened successfully
        if not cap.isOpened():
            print(f"Failed to open camera with index {camera_index}")
        else:
            print(f"Successfully opened camera with index {camera_index}")
            
            # Try to read a frame
            ret, frame = cap.read()
            if ret:
                print(f"Successfully read frame from camera {camera_index}")
                print(f"Frame dimensions: {frame.shape}")
                
                # Save a test image
                test_image_path = f"camera_{camera_index}_test.jpg"
                cv2.imwrite(test_image_path, frame)
                print(f"Saved test image to {test_image_path}")
            else:
                print(f"Failed to read frame from camera {camera_index}")
            
            # Release the camera
            cap.release()
            print(f"Released camera {camera_index}")
        
        time.sleep(1)  # Wait a bit between camera tests

    print("\nCamera test completed.")

if __name__ == "__main__":
    test_camera()
