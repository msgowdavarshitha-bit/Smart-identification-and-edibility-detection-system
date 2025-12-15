# Webcam Detection Troubleshooting Guide

## Issue: Webcam Not Capturing Images of Fruits/Vegetables

### ✅ What We Fixed

1. **Lowered confidence threshold** from 0.2 to 0.1 for better detection
2. **Improved detection frequency** from 2 seconds to 1 second
3. **Enhanced image preprocessing** with better contrast enhancement
4. **Added debug mode** to see detection details in browser console
5. **Added option to show all detections** (not just fruits/vegetables)
6. **Improved error handling** and user feedback

### 🔧 Windows Webcam Permission Issues

The test shows the model works perfectly (5/5 detections), but webcam access is failing. This is a common Windows issue.

#### Solution Steps:

1. **Check Camera Privacy Settings:**
   - Press `Windows + I` to open Settings
   - Go to Privacy & Security → Camera
   - Make sure "Camera access" is ON
   - Make sure "Let apps access your camera" is ON
   - Make sure "Let desktop apps access your camera" is ON

2. **Check Browser Permissions:**
   - Open your browser (Chrome recommended)
   - Go to Settings → Privacy and Security → Site Settings → Camera
   - Make sure camera access is allowed for localhost/127.0.0.1

3. **Run as Administrator:**
   - Right-click on Command Prompt or PowerShell
   - Select "Run as administrator"
   - Navigate to your project folder
   - Run: `python app.py`

4. **Use HTTPS (Recommended):**
   - Install Flask with SSL support: `pip install pyOpenSSL`
   - Run with SSL: `python -c "from app import app; app.run(ssl_context='adhoc', host='0.0.0.0', port=5000)"`
   - Access via: `https://localhost:5000`

5. **Alternative: Use Different Port:**
   - Try running on port 8080: `python -c "from app import app; app.run(host='0.0.0.0', port=8080)"`
   - Access via: `http://localhost:8080`

### 🧪 Testing Your Setup

1. **Run the test script:**
   ```bash
   python test_webcam_detection.py
   ```

2. **Check browser console:**
   - Open webcam page
   - Press F12 to open Developer Tools
   - Go to Console tab
   - Enable "Debug Mode" checkbox
   - Look for detection messages

3. **Use the debug tools:**
   - Visit `/webcam-debug` for comprehensive camera testing
   - Visit `/webcam-test` for simple camera test

### 🎯 Tips for Better Detection

1. **Lighting:** Ensure good, even lighting on the object
2. **Distance:** Hold fruits/vegetables 6-12 inches from camera
3. **Positioning:** Keep objects centered in the frame
4. **Background:** Use a plain, contrasting background
5. **Stability:** Keep the camera steady
6. **Debug Mode:** Enable debug mode to see what's being detected

### 🔍 Debug Information

The webcam page now includes:
- **Debug Mode:** Shows detailed console logs
- **Show All Detections:** Displays non-fruit/vegetable detections
- **Detection Status:** Visual indicator when analyzing
- **Better Error Messages:** More helpful error descriptions

### 📱 Browser Compatibility

- ✅ Chrome (Recommended)
- ✅ Firefox
- ✅ Edge
- ⚠️ Safari (Mac only, limited support)

### 🚨 Common Issues

1. **"Camera access denied"**
   - Check Windows privacy settings
   - Check browser permissions
   - Try incognito/private mode

2. **"No detection found"**
   - Enable debug mode to see what's happening
   - Check if object is a fruit/vegetable
   - Try "Show All Detections" option

3. **"Camera not working"**
   - Close other apps using camera
   - Restart browser
   - Try different browser

4. **"Model not loaded"**
   - Check if `detect.h5` file exists
   - Verify model file is not corrupted

### 📞 Still Having Issues?

1. Run the test script and share the output
2. Check browser console for error messages
3. Try the webcam debug tool at `/webcam-debug`
4. Verify camera works in other applications (like Camera app)

The model detection is working perfectly - the issue is likely camera permissions or browser security settings.

