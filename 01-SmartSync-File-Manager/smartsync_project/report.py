from prettytable import PrettyTable
from pathlib import Path


def report(backup_data):
    backup_path_folder = Path(backup_data[0])
    total_files = backup_data[1] + backup_data[2]
    errors = backup_data[2]
    total_size = backup_data[3]

    table = PrettyTable()
    table.title = "📋 Backup Report"
    table.field_names = ["Property", "Details"]
    table.align["Property"] = "l"
    table.align["Details"]  = "l"

    table.add_row(["📄 Total Files", total_files])
    table.add_row(["💾 Total Size", f"{total_size / 1_048_576:.2f} MB"])
    table.add_row(["📁 Backup Location", str(backup_path_folder)])
    table.add_row(["❌ Errors", errors])

    print(table)
    return table