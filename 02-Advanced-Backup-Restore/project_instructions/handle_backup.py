import shutil
import shelve
import os
from pathlib import Path
from generate_timestamp import generate_timestamp
from log_action import log_action


def handle_backup(source, destination):
    source_path = Path(source)
    destination_path = Path(destination)

    if not source_path.exists():
        raise ValueError("Source path does not exist.")

    if not destination_path.exists():
        os.mkdir(destination_path)

    timestamp = generate_timestamp()
    backup_folder = destination_path / f"backup_{timestamp}"

    try:
        shutil.copytree(source_path, backup_folder)
    except Exception as e:
        log_action(f"BACKUP FAILED: {e}")
        print("Backup failed.")
        return

    with shelve.open(Path(__file__).parent/r"shelve_db\backup_metadata") as db:

        new_id = 1
        if db:
            ids = []
            for key in db.keys():
                ids.append(int(key))
            new_id = max(ids) + 1

        db[str(new_id)] = {
            "source": str(source_path),
            "destination": str(backup_folder),
            "date": timestamp
        }

    log_action(f"BACKUP SUCCESS ID={new_id}")
    print(f"Backup successful. ID = {new_id}")