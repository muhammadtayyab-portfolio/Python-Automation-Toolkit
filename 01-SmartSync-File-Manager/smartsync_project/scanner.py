from pathlib import Path

def scan_directory(source_path):
    dir_path = Path(source_path)
    files_matadata = []
    if not dir_path.exists():
        raise ValueError("directory does't exists...")
    elif not dir_path.is_dir():
        raise ValueError("its a file path not directory...")
    
    for file in dir_path.glob("*"):
        if file.is_file():
            file_data = {}
            stats = file.stat()
            file_data["name"] = file.name
            file_data["size"] = stats.st_size
            file_data["ext"] = file.suffix
            file_data["path"] = str(file.resolve())
            files_matadata.append(file_data)
    
    return files_matadata

            

