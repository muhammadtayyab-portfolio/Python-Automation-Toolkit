import shelve
from prettytable import PrettyTable
from pathlib import Path

def handle_list():
    with shelve.open(Path(__file__).parent/r"shelve_db\backup_metadata") as db:

        if not db:
            print("No backups found.")
            return

        table = PrettyTable()
        table.field_names = ["ID", "Source", "Destination", "Date"]

        for key in db:
            data = db[key]
            table.add_row([
                key,
                data["source"],
                data["destination"],
                data["date"]
            ])

        print(table)