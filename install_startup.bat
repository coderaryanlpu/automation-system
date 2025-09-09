
@echo off
REM Example: create a scheduled task to run face_auth.py at user logon (requires admin)
set PYTHON=%~dp0venv\Scripts\python.exe
if not exist "%PYTHON%" (
  echo Please create a virtual environment in the project root named 'venv' first.
  pause
  exit /b 1
)
schtasks /Create /SC ONLOGON /TN "FaceAuthAtLogon" /TR "\"%PYTHON%\" \"%~dp0face_auth.py\"" /F
echo Scheduled task created (FaceAuthAtLogon).
