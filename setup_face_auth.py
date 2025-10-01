#!/usr/bin/env python3
"""
Setup script for face authentication
"""

import os
import sys

def check_opencv():
    """Check OpenCV installation"""
    try:
        import cv2
        print(f"✓ OpenCV {cv2.__version__} installed")
        
        # Check face module
        try:
            cv2.face.LBPHFaceRecognizer_create()
            print("✓ OpenCV face module available")
            return True
        except AttributeError:
            print("✗ OpenCV face module missing")
            print("Installing opencv-contrib-python...")
            os.system("pip install opencv-contrib-python")
            return True
    except ImportError:
        print("✗ OpenCV not installed")
        print("Installing OpenCV...")
        os.system("pip install opencv-python opencv-contrib-python")
        return True

def setup_directories():
    """Create required directories"""
    dirs = [
        'engine/auth/samples',
        'engine/auth/trainer'
    ]
    
    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)
        print(f"✓ Directory created: {dir_path}")

def check_cascade_file():
    """Check if cascade file exists"""
    cascade_path = "engine/auth/haarcascade_frontalface_default.xml"
    if os.path.exists(cascade_path):
        print(f"✓ Cascade file exists: {cascade_path}")
        return True
    else:
        print(f"✗ Cascade file missing: {cascade_path}")
        print("Please download from OpenCV GitHub repository")
        return False

def capture_samples():
    """Capture face samples"""
    print("\n=== Face Sample Capture ===")
    print("This will capture 100 photos of your face for training")
    
    response = input("Do you want to capture face samples now? (y/n): ")
    if response.lower() == 'y':
        try:
            from engine.auth.sample import capture_samples
            capture_samples()
            return True
        except Exception as e:
            print(f"Error capturing samples: {e}")
            return False
    return False

def train_model():
    """Train face recognition model"""
    print("\n=== Face Model Training ===")
    
    # Check if samples exist
    samples_dir = "engine/auth/samples"
    if not os.path.exists(samples_dir):
        print("No samples directory found")
        return False
    
    sample_files = [f for f in os.listdir(samples_dir) if f.endswith('.jpg')]
    if not sample_files:
        print("No face samples found")
        return False
    
    print(f"Found {len(sample_files)} face samples")
    
    response = input("Do you want to train the model now? (y/n): ")
    if response.lower() == 'y':
        try:
            from engine.auth.trainer import train_face_model
            return train_face_model()
        except Exception as e:
            print(f"Error training model: {e}")
            return False
    return False

def test_camera():
    """Test camera functionality"""
    print("\n=== Camera Test ===")
    
    try:
        import cv2
        
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print("✓ Camera working")
                cv2.imshow("Camera Test", frame)
                cv2.waitKey(2000)
                cv2.destroyAllWindows()
                cap.release()
                return True
            else:
                print("✗ Camera can't capture frames")
        else:
            print("✗ Camera not accessible")
        
        cap.release()
        return False
        
    except Exception as e:
        print(f"Camera test error: {e}")
        return False

def main():
    print("JARVIS Face Authentication Setup")
    print("=" * 40)
    
    # Check OpenCV
    if not check_opencv():
        print("Please restart after OpenCV installation")
        return
    
    # Setup directories
    setup_directories()
    
    # Check cascade file
    if not check_cascade_file():
        print("Please download haarcascade_frontalface_default.xml")
        return
    
    # Test camera
    if not test_camera():
        print("Camera issues detected. Please check camera permissions.")
        return
    
    # Check if trainer exists
    trainer_path = "engine/auth/trainer/trainer.yml"
    if os.path.exists(trainer_path):
        print(f"✓ Trainer model exists: {trainer_path}")
        print("Face authentication is ready!")
    else:
        print("✗ No trainer model found")
        
        # Capture samples if needed
        if capture_samples():
            # Train model
            if train_model():
                print("\n✅ Face authentication setup complete!")
            else:
                print("\n❌ Model training failed")
        else:
            print("\nTo complete setup:")
            print("1. Run: python engine/auth/sample.py")
            print("2. Run: python engine/auth/trainer.py")

if __name__ == "__main__":
    main()