# 🛡️ User Activity Monitoring Tool (Python + MySQL)

## 📌 Overview
This project is a **User Activity Monitoring System** built with **Python** and **MySQL**.  
It simulates the logging and analysis of user actions (logins, failed attempts, file access, etc.) in order to:
- Demonstrate skills in **Python programming**
- Show knowledge of **databases (MySQL)** for storing and analyzing logs
- Highlight **cybersecurity practices** such as log monitoring, suspicious behavior detection, and reporting

⚠️ **Disclaimer**:  
This project is for **educational and portfolio purposes only**. It is not designed or intended for use in monitoring real users without their knowledge or consent. The goal is to demonstrate technical skills in software engineering and cybersecurity, not to be used maliciously.

---

## 🎯 Features
- **User Management**: Add users with roles (e.g., Admin, Employee).  
- **Activity Logging**: Record events such as:
  - Successful login
  - Failed login
  - File access
  - Logout events
- **Security Analysis**:
  - Detect users with the most failed logins
  - Identify after-hours access attempts
- **Data Storage**: All logs and users stored securely in a MySQL database
- **Extendable**: Can be expanded with Flask for a dashboard or integrated with visualization tools (Matplotlib, Plotly)

---

## 🛠️ Tech Stack
- **Language**: Python 3
- **Database**: MySQL (via MySQL Workbench or server)
- **Libraries**:
  - `mysql-connector-python` → MySQL connection
  - `datetime` → timestamp logging
