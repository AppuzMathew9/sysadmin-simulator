# 🛡️ Server Guardian & Ticket Simulator

A dual-project suite designed for Junior System Engineer interview preparation.

---

## 🚀 Project 1: Server Guardian (Monitoring)
A lightweight toolset that monitors server health, checks critical web services, and provides a clean web dashboard.

### 🛠️ Setup Instructions

#### **For Windows Users:**
1.  **Open PowerShell as Administrator**.
2.  Enable script execution (if not already):
    ```powershell
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
    ```
3.  Install Flask: `pip install flask`
4.  Run the dashboard: `python app.py`
5.  Visit `http://localhost:5000`.

#### **For Linux/Ubuntu VM Users:**
1.  `chmod +x server_monitor.sh`
2.  `sudo apt install apache2 python3-pip -y`
3.  `pip3 install flask`
4.  `python3 app.py`
5.  Visit `http://localhost:5000`.

---

## 🎧 Project 2: Customer Ticket Simulator
This tool simulates real-world server support tickets. It challenges you to pick the correct troubleshooting command to solve customer issues.

### 🛠️ How to Run:
1.  Run the simulator script:
    ```bash
    python ticket_simulator.py
    ```
2.  Visit **`http://localhost:5001`** (Note: distinct port from the monitor).
3.  Practice solving tickets to level up your "Engineer Rank".

---

## 🕒 Automation (Linux Cron Job)
To log history every 5 minutes on Linux:
```cron
*/5 * * * * /bin/bash /path/to/server_monitor.sh
```

## 📋 Interview Talking Points

> "I built two interconnected projects: **Server Guardian** and a **Ticket Simulator**. 
> 
> Guardian provides real-time monitoring across **Linux (Bash) and Windows (PowerShell)**, detecting service failures and logging them automatically. 
> 
> The Ticket Simulator allowed me to practice high-pressure troubleshooting scenarios like website timeouts, permission errors, and network outages. These projects demonstrate my ability to automate monitoring while maintaining a deep understanding of the common issues customers face in a server environment."

## 📁 File Structure
- `server_monitor.sh`: Core Bash logic for system checks.
- `server_log.txt`: Generated log file (history of checks).
- `app.py`: Flask web server providing the UI.
- `requirements.txt`: Python package list.
