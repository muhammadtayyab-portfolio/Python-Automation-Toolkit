from datetime import datetime
from pathlib import Path
import os
import shutil


def create_backup(files_list,backup_path=Path(__file__).parent):
    
    now = datetime.now().strftime("%d%m%Y_%H%M%S")  
    
    backup_folder_path = backup_path / "Backup" / f"backup_{now}"
    os.makedirs(backup_folder_path, exist_ok=True)
    
    count_sucess_transfer_files = 0
    count_unsucess_transfer_files = 0
    total_size = 0
    
    for file_data in files_list:
        try:
            shutil.copy2(file_data["path"],backup_folder_path)
            total_size += int(file_data["size"])
            count_sucess_transfer_files += 1
        except Exception as e:
            count_unsucess_transfer_files += 1
            print(f"Error occur {e}")

    return str(backup_folder_path),count_sucess_transfer_files,count_unsucess_transfer_files,total_size
