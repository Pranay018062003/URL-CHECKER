# URL Safety Checker 🔐

The URL Safety Checker is a Python-based cybersecurity awareness tool designed to analyze URLs for common phishing and safety indicators.

This project aims to educate users about unsafe links and promote responsible and secure internet usage.

---

## 🚀 Features
- Checks whether a URL uses HTTPS
- Detects IP-based URLs often used in phishing
- Identifies suspicious keywords commonly found in phishing links
- Flags unusually long URLs
- Simple and beginner-friendly Python logic

---

## 🛠️ Technologies Used
- Python 3
- Regular Expressions (`re` module)

---

## 🔍 How It Works
The tool analyzes a given URL using basic security heuristics:
- HTTPS presence
- Keyword-based risk detection
- URL structure analysis
- Pattern matching using regex

Based on these checks, the URL is marked as **Safe** or **Potentially Suspicious**.

---

## ▶️ How to Run the Project

1. Clone the repository:
```bash
git clone https://github.com/your-username/url-safety-checker.git
