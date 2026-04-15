import sys
from pathlib import Path
from scanner   import scan_directory
from backup    import create_backup
from organizer import organize_files
from report    import report
from history   import save_history, load_history
from datetime  import datetime


# ─── Menu Print ──────────────────────────────────────────────────
def print_menu():
    print("\n" + "="*45)
    print("       📦  SMARTSYNC BACKUP MANAGER")
    print("="*45)
    print("  1  →  🔍  Scan Folder")
    print("  2  →  💾  Backup Banao")
    print("  3  →  📁  Files Organize Karo")
    print("  4  →  📋  Report Dekho")
    print("  5  →  📜  History Dekho")
    print("  6  →  🚀  Full Auto  (1+2+3+4+5)")
    print("  0  →  ❌  Exit")
    print("="*45)


# ─── Step 1: Scan ────────────────────────────────────────────────
def handle_scan():
    source = input("\n📂 Source folder ka path do: ").strip()
    source_path = Path(source)

    print("\n🔍 Scanning...")
    try:
        files_list = scan_directory(source_path)
        print(f"✅ {len(files_list)} files mili hain.")
        return files_list, source_path
    except ValueError as e:
        print(f"❌ Error: {e}")
        return [], None


# ─── Step 2: Backup ──────────────────────────────────────────────
def handle_backup(files_list):
    if not files_list:
        print("⚠️  Pehle scan karo! (Option 1)")
        return None

    print("\n💾 Backup ban raha hai...")
    backup_data = create_backup(files_list)
    print(f"✅ Backup complete  →  {backup_data[0]}")

    save_history({
        "last_backup" : datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "total_files" : backup_data[1] + backup_data[2],
        "backup_path" : backup_data[0],
    })

    return backup_data


# ─── Step 3: Organize ────────────────────────────────────────────
def handle_organize(backup_data):
    if not backup_data:
        print("⚠️  Pehle backup banao! (Option 2)")
        return

    print("\n📁 Files organize ho rahi hain...")
    organize_files(backup_data[0])


# ─── Step 4: Report ──────────────────────────────────────────────
def handle_report(backup_data):
    if not backup_data:
        print("⚠️  Pehle backup banao! (Option 2)")
        return

    print("\n📋 Report:\n")
    report(backup_data)


# ─── Step 5: History ─────────────────────────────────────────────
def handle_history():
    print("\n📜 Backup History:\n")
    load_history()


# ─── Step 6: Full Auto ───────────────────────────────────────────
def handle_full_auto():
    print("\n🚀 Full Auto Mode chalu...\n")

    # Scan
    files_list, source_path = handle_scan()
    if not files_list:
        print("❌ Koi file nahi mili. Auto mode band.")
        return

    # Backup
    backup_data = handle_backup(files_list)
    if not backup_data:
        return

    # Organize
    handle_organize(backup_data)

    # Report
    handle_report(backup_data)

    # History Show
    handle_history()


# ─── Main ────────────────────────────────────────────────────────
def main():
    files_list  = []   # scan ka result yahan store hoga
    backup_data = None # backup ka result yahan store hoga

    while True:
        print_menu()
        choice = input("\n👉 Option chuno (0-6): ").strip()

        if choice == "1":
            files_list, _ = handle_scan()

        elif choice == "2":
            backup_data = handle_backup(files_list)

        elif choice == "3":
            handle_organize(backup_data)

        elif choice == "4":
            handle_report(backup_data)

        elif choice == "5":
            handle_history()

        elif choice == "6":
            handle_full_auto()

        elif choice == "0":
            print("\n👋 SmartSync band ho raha hai. Allah Hafiz!\n")
            sys.exit(0)

        else:
            print("❌ Galat option! 0 se 6 ke darmiyan chuno.")


# ── Entry Point ───────────────────────────────────────────────────
if __name__ == "__main__":
    main()
