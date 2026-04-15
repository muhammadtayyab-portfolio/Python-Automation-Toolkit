import sys
from handle_backup import handle_backup
from handle_list import handle_list
from handle_restore import handle_restore
from handle_delete import handle_delete


def main():

    if len(sys.argv) < 2:
        print("Invalid command.")
        return

    command = sys.argv[1]

    try:
        if command == "backup":
            source = sys.argv[2]
            destination = sys.argv[3]
            handle_backup(source, destination)

        elif command == "list":
            handle_list()

        elif command == "restore":
            backup_id = sys.argv[2]
            handle_restore(backup_id)

        elif command == "delete":
            backup_id = sys.argv[2]
            handle_delete(backup_id)

        else:
            print("Unknown command.")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()