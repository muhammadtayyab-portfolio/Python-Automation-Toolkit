# 📦 SmartSync Backup Manager

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)
![CLI](https://img.shields.io/badge/Interface-CLI-orange)
![Contributions](https://img.shields.io/badge/Contributions-Welcome-brightgreen)

> 🚀 A powerful CLI-based file management system to scan, backup, organize, and track files automatically.

---

## ✨ Features

* 🔍 Scan directory and extract file metadata
* 💾 Create timestamp-based backups
* 📁 Organize files by type (Images, Documents, Videos, etc.)
* 📋 Generate clean reports
* 📜 Track backup history
* 🚀 Full Auto Mode (all steps in one)

---

## 🖥️ CLI Demo

### 🔹 Menu

```
=============================================
       📦  SMARTSYNC BACKUP MANAGER
=============================================
  1  →  🔍  Scan Folder
  2  →  💾  Backup Banao
  3  →  📁  Files Organize Karo
  4  →  📋  Report Dekho
  5  →  📜  History Dekho
  6  →  🚀  Full Auto
  0  →  ❌  Exit
=============================================
```

### 🔹 Scan

```
📂 Source folder ka path do: /home/user/files

🔍 Scanning...
✅ 25 files mili hain.
```

### 🔹 Backup

```
💾 Backup ban raha hai...
✅ Backup complete → Backup/backup_15042026_143210
```

### 🔹 Organize

```
📁 Files organize ho rahi hain...
Moved: image1.jpg  →  Images/
Moved: report.pdf  →  Documents/

✅ Files organized successfully!
```

### 🔹 Report

```
+----------------------+------------------------------+
| 📋 Backup Report                                      |
+----------------------+------------------------------+
| 📄 Total Files       | 25                           |
| 💾 Total Size        | 12.45 MB                     |
| 📁 Backup Location   | Backup/backup_15042026       |
| ❌ Errors            | 0                            |
+----------------------+------------------------------+
```

### 🔹 History

```
+----+---------------------+-------------+----------------------+
| #  | Date & Time         | Total Files | Backup Path          |
+----+---------------------+-------------+----------------------+
| 1  | 15/04/2026 14:32:10 | 25          | Backup/backup_...    |
+----+---------------------+-------------+----------------------+

📦 Total backups recorded: 1
```

---

## 📂 Project Structure

```
SmartSync/
│
├── main.py
├── scanner.py
├── backup.py
├── organizer.py
├── report.py
├── history.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/smartsync.git
cd smartsync
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python main.py
```

---

## 📦 Dependencies

```
prettytable==3.17.0
wcwidth==0.6.0
```

---

## 🚀 Future Improvements

* Recursive scanning
* ZIP backups
* Cloud integration
* GUI version

---

## 👨‍💻 Author

Muhammad Tayyab

---

## 📜 License

MIT License
