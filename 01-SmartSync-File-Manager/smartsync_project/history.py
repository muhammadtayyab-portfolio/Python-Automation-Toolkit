import shelve
from pathlib import Path
from datetime import datetime

HISTORY_FILE = Path(__file__).parent

def save_history(data: dict):
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with shelve.open(str(HISTORY_FILE)) as db:
        records = db.get("records", [])

        entry = {
            "last_backup" : data.get("last_backup", datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
            "total_files" : data.get("total_files", 0),
            "backup_path" : str(data.get("backup_path", "N/A")),
        }

        records.append(entry)
        db["records"]     = records
        db["last_backup"] = entry["last_backup"]
        db["total_files"] = entry["total_files"]
        db["backup_path"] = entry["backup_path"]

    print(f"✅ History saved → {entry['last_backup']}")


def load_history():
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with shelve.open(str(HISTORY_FILE)) as db:
        records = db.get("records", [])

    if not records:
        print("\n⚠️ No backup history found.\n")
        return []

    from prettytable import PrettyTable
    table = PrettyTable()
    table.title       = "🕓 Backup History"
    table.field_names = ["#", "Date & Time", "Total Files", "Backup Path"]

    for i, record in enumerate(records, start=1):
        table.add_row([i, record["last_backup"], record["total_files"], record["backup_path"]])

    print(table)
    print(f"\n📦 Total backups recorded: {len(records)}\n")
    return records