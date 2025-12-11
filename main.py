import subprocess
import sys

print("Starting Running Tracker API and UI...")

# Start API
api_process = subprocess.Popen([sys.executable, "app.py"])

# Start UI
ui_process = subprocess.Popen([sys.executable, "ui.py"])

print("API running at http://127.0.0.1:5000")
print("UI running at  http://127.0.0.1:8000")

print("Press CTRL+C to stop both servers.")

try:
    api_process.wait()
    ui_process.wait()
except KeyboardInterrupt:
    print("\nStopping servers...")
    api_process.terminate()
    ui_process.terminate()
