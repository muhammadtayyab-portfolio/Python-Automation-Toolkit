import sys
from analyzer import handle_analyze
from stats_handler import store_stats, show_stats
from log_writer import log_action
import os
from pathlib import Path


def main():

    if len(sys.argv) < 2:
        print("Invalid command.")
        return

    command = sys.argv[1]

    try:
        if command == "analyze":
            file = sys.argv[2]
            stats = handle_analyze(file)
            store_stats(stats)

        elif command == "stats":
            show_stats()

        elif command == "clear_errors":
            ERRORFile_path = Path(__file__).parent/"error"
            if os.path.exists(ERRORFile_path/"errors.log"):
                os.remove(ERRORFile_path/"errors.log")
                log_action("ERROR LOG CLEARED")
                print("errors.log deleted.")
            else:
                print("No errors.log found.")

        else:
            print("Unknown command.")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()