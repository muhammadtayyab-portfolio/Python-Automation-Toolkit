from datetime import datetime

def generate_timestamp():
    now = datetime.now()
    raw = str(now)

    date_part = raw.split(" ")[0].replace("-", "")
    time_part = raw.split(" ")[1].split(".")[0].replace(":", "")

    # slicing used intentionally (requirement)
    return f"{date_part}_{time_part[:6]}"