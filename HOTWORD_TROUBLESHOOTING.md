# 🔧 JARVIS Hotword Detection Troubleshooting Guide

## 🚨 Common Issues and Solutions

### 1. **Dependencies Missing**
```bash
# Install required packages
pip install pvporcupine pyaudio pyautogui speech_recognition
```

### 2. **PyAudio Installation Issues (Windows)**
```bash
# If pip install pyaudio fails, try:
pip install pipwin
pipwin install pyaudio

# Or download wheel from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
```

### 3. **PvPorcupine Access Key Required**
- Get free access key from: https://console.picovoice.ai/
- Update the code to use access key:
```python
porcupine = pvporcupine.create(
    access_key='YOUR_ACCESS_KEY_HERE',
    keywords=['jarvis', 'alexa']
)
```

### 4. **Microphone Permission Issues**
- Check Windows microphone permissions
- Ensure no other app is using the microphone
- Test microphone with Windows Voice Recorder

### 5. **Audio Device Problems**
- Run `test_hotword.py` to check audio devices
- Try different microphone if available
- Check Windows sound settings

## 🧪 Testing Steps

### Step 1: Test Dependencies
```bash
python test_hotword.py
```

### Step 2: Test Individual Components
```python
# Test PyAudio
import pyaudio
p = pyaudio.PyAudio()
print(f"Audio devices: {p.get_device_count()}")
p.terminate()

# Test PvPorcupine
import pvporcupine
porcupine = pvporcupine.create(keywords=['jarvis'])
print("Porcupine works!")
porcupine.delete()
```

### Step 3: Test Fallback System
```bash
python engine/simple_hotword.py
```

## 🔄 Alternative Solutions

### Option 1: Use Simple Hotword Detection
If PvPorcupine doesn't work, the system will automatically use speech recognition fallback.

### Option 2: Manual Activation
Use keyboard shortcut `Win + J` to activate Jarvis manually.

### Option 3: Voice Command Only
Skip hotword detection and use direct voice commands through the web interface.

## 🛠️ Advanced Debugging

### Check Audio Stream Settings
```python
# In features.py, add debug info:
print(f"Sample rate: {porcupine.sample_rate}")
print(f"Frame length: {porcupine.frame_length}")
print(f"Audio format: {pyaudio.paInt16}")
```

### Monitor Process Status
```bash
# Check if hotword process is running
python -c "import psutil; [print(p.info) for p in psutil.process_iter(['pid', 'name']) if 'python' in p.info['name']]"
```

### Enable Verbose Logging
Add to features.py:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📋 Checklist

- [ ] All dependencies installed
- [ ] Microphone working and accessible
- [ ] No other apps using microphone
- [ ] PvPorcupine access key configured (if needed)
- [ ] Windows microphone permissions granted
- [ ] Audio drivers up to date
- [ ] Test script runs without errors

## 🆘 Still Not Working?

1. **Use fallback mode**: The system automatically tries speech recognition if PvPorcupine fails
2. **Manual activation**: Use `Win + J` keyboard shortcut
3. **Check logs**: Look for error messages in console output
4. **Restart system**: Sometimes audio drivers need a restart
5. **Try different keywords**: Test with "alexa" instead of "jarvis"

## 📞 Support Commands

```bash
# Reinstall all dependencies
pip uninstall pvporcupine pyaudio pyautogui -y
pip install pvporcupine pyaudio pyautogui

# Test microphone access
python -c "import speech_recognition as sr; r=sr.Recognizer(); m=sr.Microphone(); print('Mic test:', r.listen(m, timeout=1))"

# Check system audio
python -c "import pyaudio; p=pyaudio.PyAudio(); [print(f'Device {i}: {p.get_device_info_by_index(i)}') for i in range(p.get_device_count())]; p.terminate()"
```