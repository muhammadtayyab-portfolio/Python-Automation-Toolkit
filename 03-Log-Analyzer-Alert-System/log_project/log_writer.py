from datetime import datetime
from pathlib import Path

def log_action(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    logFile_path =  Path(__file__).parent/"log"
    logFile_path.mkdir(parents=True, exist_ok=True)
    with open(logFile_path/"system_logs.txt", "a") as f:
        f.write(f"[{timestamp}] {message}\n")