import cv2

def test_webcam():
    """Simple test to check if webcam works"""
    print("Testing webcam access...")
    
    # Try different camera indices
    for i in range(3):
        print(f"Trying camera index {i}...")
        cap = cv2.VideoCapture(i)
        
        if cap.isOpened():
            print(f"Camera index {i} opened successfully")
            
            # Try to read a frame
            ret, frame = cap.read()
            if ret:
                print(f"Successfully read frame from camera {i}")
                cap.release()
                return i
            else:
                print(f"Failed to read frame from camera {i}")
        else:
            print(f"Failed to open camera {i}")
        
        cap.release()
    
    return None

if __name__ == "__main__":
    camera_index = test_webcam()
    if camera_index is not None:
        print(f"Webcam test successful! Use camera index {camera_index}")
    else:
        print("Cannot access webcam - all camera indices failed")