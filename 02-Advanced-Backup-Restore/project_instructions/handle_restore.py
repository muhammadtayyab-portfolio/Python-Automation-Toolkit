import shutil
import shelve
from pathlib import Path
from log_action import log_action


def handle_restore(backup_id):
    with shelve.open(Path(__file__).parent/r"shelve_db\backup_metadata") as db:

        if backup_id not in db:
            raise ValueError("Invalid backup ID.")

        backup_data = db[backup_id]
        source_backup_path = Path(backup_data["destination"])

        restore_folder = Path(Path(__file__).parent,f"restored_{backup_id}")

        try:
            shutil.copytree(source_backup_path, restore_folder)
            log_action(f"RESTORE SUCCESS ID={backup_id}")
            print("Restore successful.")
        except Exception as e:
            log_action(f"RESTORE FAILED ID={backup_id}")
            print(f"Restore failed: {e}")