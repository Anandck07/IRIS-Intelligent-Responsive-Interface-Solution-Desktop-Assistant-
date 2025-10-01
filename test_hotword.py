#!/usr/bin/env python3
"""
Test script for hotword detection debugging
Run this to check if hotword detection works independently
"""

import sys
import os

def test_dependencies():
    """Test if all required dependencies are available"""
    print("Testing dependencies...")
    
    # Test PyAudio
    try:
        import pyaudio
        print("✓ PyAudio is available")
        
        # Test audio devices
        p = pyaudio.PyAudio()
        device_count = p.get_device_count()
        print(f"✓ Found {device_count} audio devices")
        
        # Find default input device
        default_input = p.get_default_input_device_info()
        print(f"✓ Default input device: {default_input['name']}")
        p.terminate()
        
    except ImportError:
        print("✗ PyAudio not available - install with: pip install pyaudio")
        return False
    except Exception as e:
        print(f"✗ PyAudio error: {e}")
        return False
    
    # Test PvPorcupine
    try:
        import pvporcupine
        print("✓ PvPorcupine is available")
        
        # Test Porcupine initialization
        try:
            porcupine = pvporcupine.create(keywords=["jarvis"])
            print("✓ Porcupine initialized successfully")
            porcupine.delete()
        except Exception as e:
            print(f"✗ Porcupine initialization failed: {e}")
            print("  Try with access key: pvporcupine.create(access_key='YOUR_KEY', keywords=['jarvis'])")
            return False
            
    except ImportError:
        print("✗ PvPorcupine not available - install with: pip install pvporcupine")
        return False
    
    # Test PyAutoGUI
    try:
        import pyautogui
        print("✓ PyAutoGUI is available")
    except ImportError:
        print("✗ PyAutoGUI not available - install with: pip install pyautogui")
    
    return True

def test_hotword_detection():
    """Test the actual hotword detection function"""
    print("\nTesting hotword detection...")
    
    try:
        from engine.features import hotword
        print("✓ Hotword function imported successfully")
        
        print("Starting hotword detection test...")
        print("Say 'jarvis' or 'alexa' to test detection")
        print("Press Ctrl+C to stop")
        
        hotword()
        
    except KeyboardInterrupt:
        print("\nTest stopped by user")
    except Exception as e:
        print(f"✗ Hotword detection error: {e}")
        return False
    
    return True

def main():
    print("JARVIS Hotword Detection Test")
    print("=" * 40)
    
    # Test dependencies first
    if not test_dependencies():
        print("\n❌ Dependency test failed. Please install missing packages.")
        sys.exit(1)
    
    print("\n✅ All dependencies are available!")
    
    # Test hotword detection
    input("\nPress Enter to start hotword detection test...")
    test_hotword_detection()
    
    print("\nTest completed.")

if __name__ == "__main__":
    main()