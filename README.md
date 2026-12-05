# 🔐 Cyber Security Toolkit v1.2

A Streamlit-based Cyber Security Toolkit that provides a collection of security-focused utilities for password analysis, password generation, hashing, log analysis, URL inspection, and phishing detection.

This project was built to strengthen Python programming skills while applying practical cybersecurity concepts in a user-friendly web application.

## 📸 Screenshots

### Home Dashboard

![Home Dashboard](assets/home.png)

### Password Generator

![Password Generator](assets/password-generator.png)

### Phishing Detector

![Phishing Detector](assets/phishing-detector.png)

## 🚀 Features

### 🔑 Password Strength Checker
Analyse passwords against common security criteria:

- Minimum length
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters

Provides a strength rating and a detailed checklist.

### 🔐 Password Generator
Generate secure passwords using Python's `secrets` module.

Customisable options:

- Length (8–32 characters)
- Include numbers
- Include special characters

Generated passwords are suitable for strong account security.

### #️⃣ Hash Generator
Generate hashes for:

#### Text
- MD5
- SHA1
- SHA256

#### Files
Upload a file and generate:

- MD5
- SHA1
- SHA256

Displays file name and size information.

### 📂 Log Analyzer
Upload a log file and analyse:

- Failed login attempts
- Successful login attempts
- Most active IP address

Designed to simulate basic security monitoring and log analysis workflows.

### 🌐 URL Checker
Inspect URLs for potential security concerns:

- HTTPS usage
- Suspicious domain extensions
- Unusual URL length
- Presence of @ symbols
- URL path information

### 📧 Phishing Detector
Analyse email content for indicators of phishing attempts:

- Suspicious keywords
- Non-secure HTTP links
- Suspicious email domains
- Basic impersonation detection
- Risk scoring

## 🛠 Technologies Used

- Python
- Streamlit
- hashlib
- secrets
- re (Regular Expressions)
- urllib.parse

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/cyber-security-toolkit.git
```

Move into the project directory:

```bash
cd cyber-security-toolkit
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 🎯 Learning Objectives

This project was created to develop skills in:

- Python programming
- Streamlit application development
- Cybersecurity concepts
- File handling
- Data analysis
- Password security
- Hashing algorithms
- Phishing awareness
- URL analysis

## 🔮 Future Enhancements

Potential future features:

- File integrity monitoring
- Security awareness quiz
- Threat intelligence feeds
- WHOIS lookups
- Malware hash lookups
- Additional phishing detection techniques

## 📄 Disclaimer

This toolkit is intended for educational and learning purposes. It should not be considered a replacement for professional security tools or security audits.

## 👨‍💻 Author

Built by Craig as part of a Python and Cyber Security learning journey.