import json
import os

# Use absolute path to ensure config file is found
CONFIG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "face_auth_config.json")

def get_face_auth_status():
    """Get current face authentication status"""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
                return config.get('face_auth_enabled', True)
        except:
            return True
    return True

def set_face_auth_status(enabled):
    """Set face authentication status"""
    config = {'face_auth_enabled': enabled}
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f)
    return enabled

def toggle_face_auth():
    """Toggle face authentication on/off"""
    current_status = get_face_auth_status()
    new_status = not current_status
    set_face_auth_status(new_status)
    return new_status