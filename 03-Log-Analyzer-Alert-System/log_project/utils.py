from datetime import datetime


def generate_timestamp():
    now = datetime.now()
    raw = str(now)

    date = raw.split(" ")[0].replace("-", "")
    time = raw.split(" ")[1].split(".")[0].replace(":", "")

    return f"{date}_{time[:6]}"


def validate_file(path):
    from pathlib import Path

    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError("Log file does not exist.")

    if file_path.stat().st_size == 0:
        raise ValueError("Log file is empty.")

    return file_path

