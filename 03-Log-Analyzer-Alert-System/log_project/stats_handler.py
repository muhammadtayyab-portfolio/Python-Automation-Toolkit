import shelve
from pathlib import Path
from prettytable import PrettyTable


def store_stats(data):
    ShelveFile_path =  Path(__file__).parent/"databace"

    ShelveFile_path.mkdir(parents=True, exist_ok=True)

    with shelve.open(str(ShelveFile_path / "log_history")) as db:

        if "history" not in db:
            db["history"] = []

        history = db["history"]
        history.append(data)

        db["history"] = history   



def show_stats():
    ShelveFile_path = Path(__file__).parent/"databace"
    with shelve.open(ShelveFile_path/"log_history") as db:

        if "history" not in db or not db["history"]:
            print("No stats available.")
            return

        table = PrettyTable()
        table.field_names = ["File", "Errors", "Warnings", "Date"]

        for entry in db["history"]:
            table.add_row([
                entry["file"],
                entry["errors"],
                entry["warnings"],
                entry["date"]
            ])

        print(table)