import os
import eel

from engine.features import *
from engine.command import *
from engine.auth import recoganize
def start():
    
    eel.init("www")

    playAssistantSound()
    
    @eel.expose
    def updateFaceAuthUI(status):
        """Update face auth status in UI"""
        try:
            eel.updateFaceAuthStatus(status)
        except:
            print(f"Face auth status: {status}")
    
    @eel.expose
    def getFaceAuthStatus():
        """Get current face auth status for UI"""
        try:
            from engine.face_auth_config import get_face_auth_status
            status = get_face_auth_status()
            status_text = "Enabled" if status else "Disabled"
            print(f"Direct status check: {status_text}")
            eel.updateFaceAuthStatus(status_text)
            return status_text
        except Exception as e:
            print(f"Error getting face auth status: {e}")
            return "Error"
    
    @eel.expose
    def enableFaceAuth():
        """Enable face authentication"""
        try:
            from engine.face_auth_config import set_face_auth_status
            set_face_auth_status(True)
            eel.updateFaceAuthStatus("Enabled")
            return "Enabled"
        except Exception as e:
            print(f"Error enabling face auth: {e}")
            return "Error"
    
    @eel.expose
    def disableFaceAuth():
        """Disable face authentication"""
        try:
            from engine.face_auth_config import set_face_auth_status
            set_face_auth_status(False)
            eel.updateFaceAuthStatus("Disabled")
            return "Disabled"
        except Exception as e:
            print(f"Error disabling face auth: {e}")
            return "Error"
    
    @eel.expose
    def init():
        try:
            # Try to connect to ADB device with longer timeout
            print("Running device.bat...")
            result = subprocess.run([r'device.bat'], timeout=10)
            if result.returncode == 0:
                print("Device connection successful")
            else:
                print("Device connection failed, continuing without phone control")
        except (subprocess.TimeoutExpired, FileNotFoundError):
            print("ADB connection failed or timed out, continuing without device connection")
        except Exception as e:
            print(f"Device connection error: {e}")
        eel.hideLoader()
        
        # Check if face recognition is enabled
        try:
            from engine.face_auth_config import get_face_auth_status
            if get_face_auth_status():
                # Face recognition with retry functionality
                max_retries = 3
                retry_count = 0
                
                while retry_count < max_retries:
                    speak("Ready for Face Authentication")
                    flag = recoganize.AuthenticateFace()
                    
                    if flag == 1:
                        eel.hideFaceAuth()
                        speak("Face Authentication Successful")
                        eel.hideFaceAuthSuccess()
                        speak("Hello, Welcome Sir, How can i Help You")
                        eel.hideStart()
                        playAssistantSound()
                        break
                    else:
                        retry_count += 1
                        if retry_count < max_retries:
                            speak(f"Face Authentication Failed. Retrying... Attempt {retry_count + 1} of {max_retries}")
                        else:
                            speak("Access Denied. Face Authentication Required. Closing Jarvis.")
                            exit()
            else:
                # Skip face authentication
                speak("Face recognition disabled, starting Jarvis")
                eel.hideFaceAuth()
                eel.hideFaceAuthSuccess()
                speak("Hello, Welcome Sir, How can i Help You")
                eel.hideStart()
                playAssistantSound()
        except:
            # Default to face auth with retry if config fails
            max_retries = 3
            retry_count = 0
            
            while retry_count < max_retries:
                speak("Ready for Face Authentication")
                flag = recoganize.AuthenticateFace()
                
                if flag == 1:
                    eel.hideFaceAuth()
                    speak("Face Authentication Successful")
                    eel.hideFaceAuthSuccess()
                    speak("Hello, Welcome Sir, How can i Help You")
                    eel.hideStart()
                    playAssistantSound()
                    break
                else:
                    retry_count += 1
                    if retry_count < max_retries:
                        speak(f"Face Authentication Failed. Retrying... Attempt {retry_count + 1} of {max_retries}")
                    else:
                        speak("Access Denied. Face Authentication Required. Closing Jarvis.")
                        exit()
    os.system('start msedge.exe --app="http://localhost:8000/index.html"')

    eel.start('index.html', mode=None, host='localhost', block=True)