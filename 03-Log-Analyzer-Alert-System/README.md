# 📊 CLI Log Analyzer

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![CLI](https://img.shields.io/badge/Interface-CLI-orange)
![Status](https://img.shields.io/badge/Status-Stable-success)
![License](https://img.shields.io/badge/License-MIT-green)

> ⚡ A command-line tool to **analyze log files, detect errors, generate alerts, and track statistics**.

---

## ✨ Features

* 📂 Analyze log files line-by-line
* ❌ Count ERROR, WARNING, INFO logs
* 📅 Track log frequency by date
* 🧾 Extract last 10 log entries
* 🚨 Auto alert when errors exceed threshold
* 📁 Save error logs separately
* 📊 Store & view analysis history
* 📝 System logging

---

## 🖥️ CLI Usage

### 🔹 Analyze Log File

```bash
python main.py analyze <log_file_path>
```

Example:

```bash
python main.py analyze logs/app.log
```

---

### 🔹 Show Stats History

```bash
python main.py stats
```

---

### 🔹 Clear Error Logs

```bash
python main.py clear_errors
```

---

## 🖥️ CLI Demo

### 🔹 Analyze Output

```
Total Lines: 120
Errors: 25
Warnings: 10
Info: 85
Unique Dates: 3
Latest 10 Logs:
[2026-04-15] INFO Server started
[2026-04-15] ERROR Database failed
...
```

---

### 🔹 Stats Output

```
+----------------------+--------+----------+------------------+
| File                 | Errors | Warnings | Date             |
+----------------------+--------+----------+------------------+
| logs/app.log         | 25     | 10       | 20260415_143210  |
+----------------------+--------+----------+------------------+
```

---

## 📂 Project Structure

```
project/
│
├── main.py
├── analyzer.py
├── stats_handler.py
├── log_writer.py
├── utils.py
│
├── databace/
│   └── log_history
│
├── log/
│   └── system_logs.txt
│
├── error/
│   └── errors.log
│
├── alerts/
│   └── alert_*.txt
│
└── requirements.txt
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/log-analyzer.git
cd log-analyzer
pip install -r requirements.txt
```

---

## ▶️ Run

```bash
python main.py <command>
```

---

## 🧠 How It Works

### 📌 Log Analysis

* Reads file line-by-line
* Extracts date using slicing (`line[:10]`)
* Counts:

  * ERROR
  * WARNING
  * INFO

---

### 📌 Error Handling

* ERROR logs saved to:

  ```
  error/errors.log
  ```

---

### 📌 Alert System

* If errors > 20:

  ```
  alerts/alert_YYYYMMDD_HHMMSS.txt
  ```

---

### 📌 Stats Storage

* Uses `shelve` database
* Stores:

  * File name
  * Error count
  * Warning count
  * Timestamp

---

### 📌 Logging System

* All actions logged in:

  ```
  log/system_logs.txt
  ```

Example:

```
[2026-04-15 14:32:10] ANALYZED logs/app.log ERRORS=25
```

---

## 📦 Dependencies

```
prettytable==3.17.0
wcwidth==0.6.0
```

---

## 🚀 Future Improvements

* Real-time log monitoring
* Regex-based filtering
* Export reports (CSV/JSON)
* Visualization dashboard
* Email alerts

---

## 👨‍💻 Author

Muhammad Tayyab

---

## 📜 License

MIT License
