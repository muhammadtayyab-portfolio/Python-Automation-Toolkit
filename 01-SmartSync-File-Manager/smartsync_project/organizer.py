from pathlib import Path
import shutil

EXTENSION_MAP = {
    "Images":    [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".csv"],
    "Videos":    [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv"],
    "Audio":     [".mp3", ".wav", ".aac", ".flac"],
    "Others":    []  
}
def get_folder_for_extension(ext: str):
    for folder, extensions in EXTENSION_MAP.items():
        if ext.lower() in extensions:
            return folder
    return "Others"

def organize_files(backup_folder) :
    backup_folder_path = Path(backup_folder)
    
    if not backup_folder_path.exists():
        raise ValueError("your backup folder does't exists...\nPlease make backup first...")
    
    for folder_name in EXTENSION_MAP.keys():
        (backup_folder_path / folder_name).mkdir(parents=True, exist_ok=True)
        
    for files in backup_folder_path.glob("*"):
        if files.is_file(): 
            ext = files.suffix
            target_folder = get_folder_for_extension(ext)
            destination = backup_folder_path / target_folder / files.name
            shutil.move(str(files), str(destination))
            print(f"Moved: {files.name}  →  {target_folder}/")
    
    print("\n✅ Files organized successfully!")


