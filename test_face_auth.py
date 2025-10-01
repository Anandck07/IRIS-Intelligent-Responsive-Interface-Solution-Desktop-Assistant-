#!/usr/bin/env python3
"""
Test script for face authentication
"""

import os
import sys

def check_files():
    """Check if required files exist"""
    print("Checking required files...")
    
    files_to_check = [
        'engine/auth/trainer/trainer.yml',
        'engine/auth/haarcascade_frontalface_default.xml'
    ]
    
    all_exist = True
    for file_path in files_to_check:
        if os.path.exists(file_path):
            print(f"✓ {file_path} exists")
        else:
            print(f"✗ {file_path} missing")
            all_exist = False
    
    return all_exist

def test_opencv():
    """Test OpenCV installation"""
    print("\nTesting OpenCV...")
    
    try:
        import cv2
        print(f"✓ OpenCV version: {cv2.__version__}")
        
        # Test face module
        try:
            recognizer = cv2.face.LBPHFaceRecognizer_create()
            print("✓ OpenCV face module available")
            return True
        except AttributeError:
            print("✗ OpenCV face module not available")
            print("  Install with: pip install opencv-contrib-python")
            return False
            
    except ImportError:
        print("✗ OpenCV not available")
        print("  Install with: pip install opencv-python opencv-contrib-python")
        return False

def test_camera():
    """Test camera access"""
    print("\nTesting camera...")
    
    try:
        import cv2
        
        # Try camera 0 with DirectShow
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print("✓ Camera accessible")
                cap.release()
                return True
            else:
                print("✗ Camera opened but can't read frames")
        else:
            print("✗ Camera not accessible")
        
        cap.release()
        return False
        
    except Exception as e:
        print(f"✗ Camera test error: {e}")
        return False

def test_face_auth():
    """Test face authentication function"""
    print("\nTesting face authentication...")
    
    try:
        from engine.auth.recoganize import AuthenticateFace
        print("✓ Face auth module imported")
        
        print("Starting face authentication test...")
        print("Look at the camera when it opens")
        
        result = AuthenticateFace()
        
        if result == 1:
            print("✓ Face authentication successful")
        else:
            print("✗ Face authentication failed")
            
        return result == 1
        
    except Exception as e:
        print(f"✗ Face auth error: {e}")
        return False

def main():
    print("JARVIS Face Authentication Test")
    print("=" * 40)
    
    # Check files
    if not check_files():
        print("\n❌ Required files missing. Please ensure trainer model is created.")
        return
    
    # Test OpenCV
    if not test_opencv():
        print("\n❌ OpenCV test failed.")
        return
    
    # Test camera
    if not test_camera():
        print("\n❌ Camera test failed.")
        return
    
    print("\n✅ All preliminary tests passed!")
    
    # Test face auth
    input("\nPress Enter to test face authentication...")
    if test_face_auth():
        print("\n✅ Face authentication working!")
    else:
        print("\n❌ Face authentication failed.")

if __name__ == "__main__":
    main()