import shutil
import shelve
from pathlib import Path
from log_action import log_action


def handle_delete(backup_id):
    with shelve.open(Path(__file__).parent/r"shelve_db\backup_metadata") as db:

        if backup_id not in db:
            raise ValueError("Invalid backup ID.")

        backup_data = db[backup_id]
        backup_path = Path(backup_data["destination"])

        try:
            shutil.rmtree(backup_path)
            del db[backup_id]

            log_action(f"DELETE SUCCESS ID={backup_id}")
            print("Backup deleted successfully.")

        except Exception as e:
            log_action(f"DELETE FAILED ID={backup_id}")
            print(f"Delete failed: {e}")