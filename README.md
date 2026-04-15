# 🚀 Python CLI Automation Suite

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Projects](https://img.shields.io/badge/Projects-3-informational)
![CLI](https://img.shields.io/badge/Interface-CLI-orange)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)

> 💼 A collection of **real-world CLI tools** built in Python for automation, file management, backup systems, and log analysis.

---

## 📦 Projects Included

### 1️⃣ SmartSync File Manager

> 📂 Scan → 💾 Backup → 📁 Organize → 📊 Report → 📜 History

* File scanning with metadata
* Timestamp-based backups
* Auto file organization (Images, Docs, Videos, etc.)
* PrettyTable reports
* Backup history tracking
* Full automation mode

---

### 2️⃣ Advanced Backup Restore

> 🗂️ Backup → 📜 List → ♻️ Restore → ❌ Delete

* Full directory backup using `shutil.copytree`
* Unique backup IDs using `shelve`
* Restore and delete backups
* Persistent metadata storage
* Logging system

---

### 3️⃣ Log Analyzer Alert System

> 📊 Analyze → 🚨 Alert → 📈 Stats

* Log file analysis (ERROR / WARNING / INFO)
* Date-wise frequency tracking
* Auto alert if errors exceed threshold
* Error log extraction
* Stats history using `shelve`
* System logging

---

## 🖥️ CLI Overview

```id="dzc44o"
# SmartSync
python main.py

# Backup CLI
python main.py backup <source> <destination>
python main.py list
python main.py restore <id>
python main.py delete <id>

# Log Analyzer
python main.py analyze <logfile>
python main.py stats
python main.py clear_errors
```

---

## 🏗️ Architecture

```id="01mivv"
                ┌───────────────────────┐
                │     CLI Interface     │
                └──────────┬────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
 SmartSync        Backup Manager      Log Analyzer
 (Automation)     (File System)       (Monitoring)
```

---

## 📂 Repository Structure

```id="vrb58w"
Python-Automation-Toolkit/
│
├── 01-SmartSync-File-Manager/
├── 02-Advanced-Backup-Restore/
├── 03-Log-Analyzer-Alert-System/
│
└── README.md   # Master README
```

---

## ⚙️ Installation

```bash id="jn89va"
git clone https://github.com/muhammadtayyab-portfolio/Python-Automation-Toolkit.git
cd Python-Automation-Toolkit
pip install -r requirements.txt
```

---

## 🧠 Core Concepts Used

* 📁 File Handling (`pathlib`, `os`, `shutil`)
* 🗃️ Persistent Storage (`shelve`)
* 📊 CLI Tables (`PrettyTable`)
* 🕓 Timestamp Generation
* ⚠️ Error Handling & Logging
* 🔄 Modular Architecture

---

## 📦 Dependencies

```txt id="kp6j4k"
prettytable==3.17.0
wcwidth==0.6.0
```

---

## 🔥 Why This Project is Strong

* Real-world problem solving
* Multiple independent systems
* Clean modular design
* CLI-based user interaction
* Persistent data handling
* Scalable architecture

---

## 🚀 Future Enhancements

* GUI versions (Tkinter / PyQt)
* Cloud integration (AWS / Google Drive)
* File compression & encryption
* Real-time monitoring
* REST API layer

---

## 👨‍💻 Author

**Muhammad Tayyab**
💼 Python Developer | Automation Enthusiast

---

## 🌟 Portfolio Value

This project demonstrates:

* Problem-solving ability
* System design thinking
* Clean code structure
* Practical Python skills

---

## 📜 License

MIT License

