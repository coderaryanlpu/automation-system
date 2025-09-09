
# Automation System (Selenium, Python, C++, OpenCV, ML)

This project is a scaffold implementing:
- Selenium-based automation (automation.py)
- Wi-Fi Auto-Connect helper (wifi_autoconnect.py)
- Facial recognition authentication (face_auth.py & train_faces.py)
- Example .NET integration via pythonnet (windows_integration.py)
- Startup installer script for Windows (install_startup.bat)
- C++ helper placeholder (cpp_helper/fast_hash.cpp)

**Important notes**
- This is a developer scaffold. Running Wi‑Fi or OS-level changes may require Administrator privileges.
- For facial recognition you'll need real labeled face images in `data/faces/<label>/`.
- For Selenium automation, install a browser driver (chromedriver/geckodriver) matched to your browser.
- Tested on Windows 10/11 (some features use `netsh` or pythonnet).

## Quick start (Windows)
1. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Train the face model (after adding images to `data/faces/`):
   ```powershell
   python train_faces.py
   ```
3. Test face authentication:
   ```powershell
   python face_auth.py
   ```
4. Run Selenium automation example:
   ```powershell
   python automation.py
   ```
5. Use Wi‑Fi auto-connect (example):
   ```powershell
   python wifi_autoconnect.py --ssid "MySSID" --profile "MyProfileName"
   ```
6. (Optional) Integrate with Windows .NET via pythonnet (see windows_integration.py).

## Files
- `automation.py` — Selenium automation sample (open page, click, fill form)
- `wifi_autoconnect.py` — Connect to Wi‑Fi using `netsh` (Windows)
- `train_faces.py` — Train LBPH face recognizer from `data/faces/`
- `face_auth.py` — Recognize face from webcam and authenticate
- `windows_integration.py` — Example showing how to call a .NET method via pythonnet
- `install_startup.bat` — Install Python script to run at user login (creates scheduled task)
- `requirements.txt` — Python package list
- `cpp_helper/fast_hash.cpp` — placeholder C++ helper (example purpose)
- `data/` — placeholder folders for models and faces
