import cv2
import time

def test_camera():
    print("Testing camera access...")
    
    # Try different camera indices
    for camera_index in range(3):
        print(f"Trying camera index {camera_index}...")
        
        try:
            # Try with DirectShow backend (Windows)
            cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)
            
            if not cap.isOpened():
                print(f"Camera {camera_index} with DSHOW: Failed to open")
                cap.release()
                
                # Try without backend specification
                cap = cv2.VideoCapture(camera_index)
                
                if not cap.isOpened():
                    print(f"Camera {camera_index} default: Failed to open")
                    cap.release()
                    continue
                else:
                    print(f"Camera {camera_index} default: Opened successfully")
            else:
                print(f"Camera {camera_index} with DSHOW: Opened successfully")
            
            # Test reading frames
            ret, frame = cap.read()
            if ret:
                print(f"Camera {camera_index}: Frame read successfully - {frame.shape}")
                
                # Show camera for 3 seconds
                cv2.imshow(f'Camera Test {camera_index}', frame)
                cv2.waitKey(3000)
                cv2.destroyAllWindows()
                
                cap.release()
                return camera_index
            else:
                print(f"Camera {camera_index}: Failed to read frame")
                
            cap.release()
            
        except Exception as e:
            print(f"Camera {camera_index}: Error - {e}")
    
    print("No working camera found")
    return None

if __name__ == "__main__":
    working_camera = test_camera()
    if working_camera is not None:
        print(f"Working camera found at index: {working_camera}")
    else:
        print("No camera available")