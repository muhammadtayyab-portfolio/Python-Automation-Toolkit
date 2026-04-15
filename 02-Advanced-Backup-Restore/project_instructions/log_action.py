from datetime import datetime
from pathlib import Path

def log_action(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(Path(__file__).parent/r"log\backup_logs.txt", "a") as f:
        f.write(f"[{timestamp}] {message}\n")