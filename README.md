# 🔐 Cyber Security Toolkit v1.4

A Streamlit-based Cyber Security Toolkit that provides a collection of security-focused utilities for password analysis, password generation, hashing, log analysis, URL inspection, threat intelligence, and security awareness training.

This project was built to strengthen Python programming skills while applying practical cybersecurity concepts in a user-friendly web application.

## 📸 Screenshots

### Home Dashboard

![Home Dashboard](assets/home.png)

### Password Generator

![Password Generator](assets/password-generator.png)

### Phishing Detector

![Phishing Detector](assets/phishing-detector.png)

### KEV Catalog

![KEV Catalog](assets/Known-Exploited-Vulnerabilities.png)

### Security Awareness Quiz

![Security Awareness Quiz](assets/Security-Awareness-Quiz.png)

## 🚀 Features

### 🔑 Password Strength Checker

Analyse passwords against common security criteria:

- Minimum length
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters

Provides a strength rating and detailed checklist.

### 🔐 Password Generator

Generate secure passwords using Python's `secrets` module.

Features:

- Adjustable password length
- Optional numbers
- Optional special characters
- Cryptographically secure randomness

### #️⃣ Hash Generator

Generate hashes for text and uploaded files.

Supported algorithms:

- MD5
- SHA1
- SHA256

Displays file information and generated hash values.

### 📂 Log Analyzer

Upload and analyse log files.

Provides:

- Failed login count
- Successful login count
- Most active IP address

### 🌐 URL Checker

Inspect URLs for potential security concerns:

- HTTPS validation
- Suspicious domain extensions
- Unusual URL length
- @ symbol detection
- URL path analysis

### 📧 Phishing Detector

Analyse email messages and identify common phishing indicators:

- Suspicious keywords
- Non-secure HTTP links
- Suspicious domains
- Basic sender impersonation checks
- Risk scoring

### 🚨 Known Exploited Vulnerabilities (KEV) Catalog

View threat intelligence from the CISA Known Exploited Vulnerabilities Catalog.

Features:

- Live vulnerability feed
- Search by CVE, vendor, or product
- Vendor filtering
- CVE detail links
- Threat-type identification
- Cached API responses for performance

### 🎓 Security Awareness Quiz

Test your cybersecurity knowledge through an interactive quiz.

Features:

- Multiple-choice questions
- Automatic scoring
- Feedback based on performance
- Review of correct answers

## 🛠 Technologies Used

- Python
- Streamlit
- Requests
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
- Cybersecurity awareness
- Threat intelligence
- Password security
- Hashing algorithms
- API integration
- File handling
- Data analysis
- Security best practices

## 🔮 Future Enhancements

Potential future features:

- Security news feed
- Dashboard analytics
- Quiz score tracking
- File integrity verification
- Additional threat intelligence sources
- Security reporting dashboard

## 📄 Disclaimer

This toolkit is intended for educational and learning purposes and should not be considered a replacement for professional security tools or security audits.

## 👨‍💻 Author

Built by Craig as part of a Python and Cyber Security learning journey.