# 🗂️ CLI Backup & Restore Manager

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![CLI](https://img.shields.io/badge/Interface-CLI-orange)
![Status](https://img.shields.io/badge/Status-Stable-success)
![License](https://img.shields.io/badge/License-MIT-green)

> ⚡ A command-line tool to **backup, list, restore, and delete backups** with logging and persistent storage.

---

## ✨ Features

* 📦 Create full directory backups
* 🆔 Unique backup IDs using `shelve`
* 📜 List all backups in table format
* ♻️ Restore backups easily
* ❌ Delete backups safely
* 🕓 Timestamp-based naming
* 🧾 Logging system for all actions

---

## 🖥️ CLI Usage

### 🔹 Backup

```bash
python main.py backup <source_path> <destination_path>
```

Example:

```bash
python main.py backup /home/user/data /home/user/backups
```

---

### 🔹 List Backups

```bash
python main.py list
```

---

### 🔹 Restore Backup

```bash
python main.py restore <backup_id>
```

---

### 🔹 Delete Backup

```bash
python main.py delete <backup_id>
```

---

## 🖥️ CLI Demo

### 🔹 Backup

```
Backup successful. ID = 1
```

---

### 🔹 List

```
+----+----------------+----------------------+-------------------+
| ID | Source         | Destination          | Date              |
+----+----------------+----------------------+-------------------+
| 1  | /data          | /backups/backup_...  | 20260415_143210   |
+----+----------------+----------------------+-------------------+
```

---

### 🔹 Restore

```
Restore successful.
```

---

### 🔹 Delete

```
Backup deleted successfully.
```

---

## 📂 Project Structure

```
project/
│
├── main.py
├── handle_backup.py
├── handle_restore.py
├── handle_delete.py
├── handle_list.py
├── generate_timestamp.py
├── log_action.py
│
├── shelve_db/
│   └── backup_metadata
│
├── log/
│   └── backup_logs.txt
│
└── requirements.txt
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/backup-cli.git
cd backup-cli
pip install -r requirements.txt
```

---

## ▶️ Run

```bash
python main.py <command>
```

---

## 🧠 How It Works

### 📌 Backup

* Copies entire directory using `shutil.copytree`
* Creates folder:

  ```
  backup_YYYYMMDD_HHMMSS
  ```
* Stores metadata in `shelve`

---

### 📌 Storage System

* Uses Python `shelve` DB
* Each backup has:

  * ID
  * Source path
  * Destination path
  * Timestamp

---

### 📌 Logging

* All actions logged in:

  ```
  log/backup_logs.txt
  ```

Example:

```
[2026-04-15 14:32:10] BACKUP SUCCESS ID=1
```

---

## 📦 Dependencies

```
prettytable==3.17.0
wcwidth==0.6.0
```

---

## 🚀 Future Improvements

* Incremental backups
* Compression (ZIP)
* Encryption support
* Cloud backup integration
* Progress bar

---

## 👨‍💻 Author

Muhammad Tayyab

---

## 📜 License

MIT License
