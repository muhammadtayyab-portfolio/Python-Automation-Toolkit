import os
from pathlib import Path
from utils import generate_timestamp,validate_file
from log_writer import log_action


def handle_analyze(file_path):

    file_path = validate_file(Path(file_path))

    total_lines = 0
    error_count = 0
    warning_count = 0
    info_count = 0
    date_frequency = {}
    last_10_logs = []

    try:
        with open(file_path, "r") as f:
            for line in f:
                total_lines += 1

                # slicing for date extraction
                date = line[:10]

                if date not in date_frequency:
                    date_frequency[date] = 1
                else:
                    date_frequency[date] += 1

                if "ERROR" in line:
                    error_count += 1
                    ERRORFile_path = Path(__file__).parent/"error"
                    ERRORFile_path.mkdir(parents=True, exist_ok=True)
                    with open(ERRORFile_path/"errors.log", "a") as ef:
                        ef.write(line)

                elif "WARNING" in line:
                    warning_count += 1

                elif "INFO" in line:
                    info_count += 1

                last_10_logs.append(line.strip())

    except PermissionError:
        raise PermissionError("Permission denied.")
    except Exception:
        raise ValueError("Corrupted or invalid log format.")

    # slicing latest 10 logs
    latest_10 = last_10_logs[-10:]

    # Alert condition
    if error_count > 20:
        if not os.path.exists("alerts"):
            alertsFile_path = Path(__file__).parent/"alerts"
            os.makedirs(alertsFile_path, exist_ok=True)

        alert_file = alertsFile_path/f"alert_{generate_timestamp()}.txt"

        with open(alert_file, "w") as af:
            af.write(f"ERROR threshold exceeded: {error_count}")

    log_action(f"ANALYZED {file_path} ERRORS={error_count}")

    print("Total Lines:", total_lines)
    print("Errors:", error_count)
    print("Warnings:", warning_count)
    print("Info:", info_count)
    print("Unique Dates:", len(date_frequency))
    print("Latest 10 Logs:")
    for log in latest_10:
        print(log)

    return {
        "file": str(file_path),
        "errors": error_count,
        "warnings": warning_count,
        "date": generate_timestamp()
    }