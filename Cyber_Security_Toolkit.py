import hashlib
import re
import secrets
import string
from urllib.parse import urlparse

import requests
import streamlit as st

st.write(st.session_state.page)

if "page" not in st.session_state:
    st.session_state.page = "🏠 Home"
st.set_page_config(page_title="Cyber Security Toolkit v1.4", page_icon="🔐")
TOOLS = {
    "🔑 Password Strength Checker": "Analyse password strength.",
    "🔐 Password Generator": "Generate secure passwords.",
    "#️⃣ Hash Generator": "Generate file and text hashes.",
    "📂 Log Analyzer": "Analyse login logs.",
    "🌐 URL Checker": "Inspect URLs for suspicious indicators.",
    "📧 Phishing Detector": "Analyse messages for phishing risks.",
    "🚨 KEV Catalog": "View known exploited vulnerabilities.",
    "🎓 Security Awareness Quiz": "Test your cybersecurity knowledge.",
}

KEV_URL = (
    "https://www.cisa.gov/"
    "sites/default/files/feeds/"
    "known_exploited_vulnerabilities.json"
)


@st.cache_data(ttl=3600)
def get_kev_data():
    response = requests.get(KEV_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def display_vulnerability(vuln):
    cve_url = f"https://nvd.nist.gov/vuln/detail/{vuln['cveID']}"
    with st.container(border=True):
        st.write(f"### {vuln['cveID']}")
        st.write(f"**Vendor:** {vuln['vendorProject']}")
        st.write(f"**Product:** {vuln['product']}")
        st.write(f"**Date Added:** {vuln['dateAdded']}")
        st.caption(vuln["shortDescription"])
        display_severity(vuln["shortDescription"])
        st.link_button(
            "View CVE Details",
            cve_url,
        )


def display_severity(description):
    description = description.lower()
    if "remote code execution" in description:
        st.error("Remote Code Execution")
    elif "privilege" in description:
        st.warning("Privilege Escalation")
    elif "denial of service" in description:
        st.info("Denial of Service")


def page_header(title, description):
    home_button()
    st.header(title)
    st.caption(description)


def home_button():
    if st.button("🏠 Return to Home", key="home_button"):
        st.session_state.page = "🏠 Home"
        st.rerun()
    st.divider()


def display_home():
    st.header("🔐 Cyber Security Toolkit")
    st.write(
        "A collection of security tools for password analysis, hashing, log analysis, URL inspection and phishing detection."
    )
    col1, col2, col3 = st.columns(3)
    with col1, st.container(border=True):
        st.metric("Security Tools", len(TOOLS))
    with col2, st.container(border=True):
        st.metric("Version", "1.4")
    with col3, st.container(border=True):
        st.metric("Status", "Online")
    st.divider()
    st.subheader("Available Tools")
    col1, col2 = st.columns(2)
    tools_list = list(TOOLS.items())
    for i, (tool, description) in enumerate(tools_list):
        column = col1 if i % 2 == 0 else col2
        with column, st.container(border=True):
            st.write(f"### {tool}")
            st.caption(description)
            if st.button("Open", key=f"tool_{i}"):
                st.session_state.page = tool
                st.rerun()
    st.divider()
    st.success("✅ Toolkit ready for use")
    st.caption("Cyber Security Toolkit v1.4 | Built with Python and Streamlit")


def display_password():
    page_header("🔑 Password Strength Checker", "Check the strength of your passwords.")
    password = st.text_input("Enter a password", type="password")
    if password:
        has_length = len(password) >= 8
        has_upper = any(char.isupper() for char in password)
        has_lower = any(char.islower() for char in password)
        has_number = any(char.isdigit() for char in password)
        has_special = any(not char.isalnum() for char in password)
        st.subheader("Password Checklist")
        st.write(f"{'✅' if has_length else '❌'} At least 8 characters")
        st.write(f"{'✅' if has_upper else '❌'} Uppercase letter")
        st.write(f"{'✅' if has_lower else '❌'} Lowercase letter")
        st.write(f"{'✅' if has_number else '❌'} Number")
        st.write(f"{'✅' if has_special else '❌'} Special character")
        score = sum([has_length, has_upper, has_lower, has_number, has_special])
        st.divider()
        if score <= 2:
            st.error("🔴 Weak Password")
        elif score <= 4:
            st.warning("🟡 Medium Password")
        else:
            st.success("🟢 Strong Password")


def display_generator():

    page_header("🔐 Password Generator", "Generate a strong password.")
    length = st.slider("Password Length", min_value=8, max_value=32, value=16)
    include_numbers = st.checkbox("Include Numbers", value=True)
    include_symbols = st.checkbox("Include Special Characters", value=True)
    characters = string.ascii_letters
    password_chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
    ]
    if include_numbers:
        characters += string.digits
        password_chars.append(secrets.choice(string.digits))
    if include_symbols:
        characters += string.punctuation
        password_chars.append(secrets.choice(string.punctuation))
    while len(password_chars) < length:
        password_chars.append(secrets.choice(characters))
        secrets.SystemRandom().shuffle(password_chars)
    if st.button("Generate Password", key="generate_password"):
        password = "".join(password_chars)
        with st.container(border=True):
            st.success("Password Generated")
            st.code(password)
            st.caption(f"Length: {len(password)} characters")


def display_hash():

    page_header("#️⃣ Hash Generator", "Generate a hash of text or a file.")

    st.subheader("Text Hashing")

    text = st.text_area("Enter text to hash")
    if text:
        st.write("### MD5")
        st.code(hashlib.md5(text.encode()).hexdigest())
        st.write("### SHA1")
        st.code(hashlib.sha1(text.encode()).hexdigest())
        st.write("### SHA256")
        st.code(hashlib.sha256(text.encode()).hexdigest())
    st.divider()
    st.subheader("📂 File Hashing")
    uploaded_file = st.file_uploader("Choose a file")
    if uploaded_file is not None:
        st.subheader("File Information")
        st.write(f"File Name: {uploaded_file.name}")
        st.write(f"File Size: {uploaded_file.size} bytes")
        file_bytes = uploaded_file.read()
        md5_hash = hashlib.md5(file_bytes).hexdigest()
        sha1_hash = hashlib.sha1(file_bytes).hexdigest()
        sha256_hash = hashlib.sha256(file_bytes).hexdigest()
        with st.container(border=True):
            st.write("### MD5")
            st.code(md5_hash)
            st.write("### SHA1")
            st.code(sha1_hash)
            st.write("### SHA256")
            st.code(sha256_hash)


def display_log():

    page_header("📂 Log Analyzer", "Analyze log files.")
    uploaded_file = st.file_uploader("Upload log file")
    if uploaded_file:
        log_data = uploaded_file.read().decode("utf-8")
        lines = log_data.splitlines()
        failed = 0
        success = 0
        for line in lines:
            if "FAILED" in line.upper():
                failed += 1
            if "SUCCESS" in line.upper():
                success += 1
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Failed Logins", failed)
        with col2:
            st.metric("Successful Logins", success)
        ip_counts = {}
        for line in lines:
            parts = line.split()
            if len(parts) == 0:
                continue
            ip = parts[0]
            if ip in ip_counts:
                ip_counts[ip] += 1
            else:
                ip_counts[ip] = 1
        most_active_ip = max(ip_counts, key=ip_counts.get) if ip_counts else "N/A"
        with col3:
            st.metric("Most Active IP", most_active_ip)


def display_url():

    page_header("🌐 URL Checker", "Inspect URLs for suspicious indicators.")
    url = st.text_input("Enter URL")
    if url:
        parsed = urlparse(url)
        st.subheader("URL Analysis")
        if parsed.scheme == "https":
            st.success("✅ Uses HTTPS")
        else:
            st.warning("⚠️ Not using HTTPS")
        if parsed.netloc:
            st.success(f"✅ Domain: {parsed.netloc}")
        else:
            st.error("❌ Invalid URL")
            return
        if len(url) > 75:
            st.warning("⚠️ Unusually long URL")
        else:
            st.success("✅ URL length looks normal")
        if "@" in url:
            st.warning("⚠️ Contains @ symbol")
        else:
            st.success("✅ No @ symbol found")
        if parsed.path:
            st.info(f"Path: {parsed.path}")
        suspicious_tlds = (".xyz", ".top", ".click", ".zip")
        if parsed.netloc.endswith(suspicious_tlds):
            st.warning("⚠️ Suspicious domain extension")


def display_phishing():

    page_header("📧 Phishing Detector", "Analyze messages for phishing risks.")

    email_text = st.text_area("Paste an email or message")
    if email_text:
        score = 0
        suspicious_words = [
            "urgent",
            "immediately",
            "verify",
            "password",
            "account suspended",
            "click here",
            "bank",
            "payment",
            "login",
            "limited time",
        ]
        st.subheader("Analysis")
        for word in suspicious_words:
            if word in email_text.lower():
                st.warning(f"⚠️ Suspicious keyword detected: {word}")
                score += 1
        if "http://" in email_text:
            st.warning("⚠️ Non-secure HTTP link detected")
            score += 1
        emails = re.findall(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email_text
        )
        st.subheader("Sender Analysis")
        if emails:
            sender = emails[0]
            st.write(f"Detected Address: {sender}")
            suspicious_domains = [".xyz", ".top", ".click", ".work", ".zip"]
            if any(sender.endswith(domain) for domain in suspicious_domains):
                st.warning("⚠️ Uncommon email domain detected")
                score += 1
            else:
                st.success("✅ Domain appears normal")
            st.subheader("Display-name spoofing")
            if "paypal" in sender.lower() and not sender.lower().endswith(
                "@paypal.com"
            ):
                st.warning("⚠️ Sender claims to be PayPal but domain does not match")
                score += 1
        else:
            st.warning("⚠️ No email address detected")
            score += 1
        st.divider()
        if score == 0:
            st.success("✅ Low phishing risk detected")
        elif score <= 2:
            st.warning("🟡 Medium phishing risk")
        else:
            st.error("🔴 High phishing risk")
        st.metric("Risk Score", score)


def display_kev():

    page_header(
        "🚨 Known Exploited Vulnerabilities",
        "Latest entries from the CISA KEV Catalog.",
    )

    st.info("Data source: CISA Known Exploited Vulnerabilities Catalog")

    if st.button("🔄 Refresh KEV Data", key="refresh_kev"):
        st.rerun()

    try:
        with st.spinner("Loading KEV data..."):
            data = get_kev_data()

            vulnerabilities = data["vulnerabilities"]

            search_term = st.text_input("Search vendor, product or CVE")

            vendor_filter = st.selectbox(
                "Popular Vendors",
                ["All", "Microsoft", "Cisco", "Fortinet", "VMware", "Apache", "Google"],
            )

        max_results = st.slider(
            "Results",
            min_value=5,
            max_value=50,
            value=10,
        )

        if search_term:
            vulnerabilities = [
                vuln
                for vuln in vulnerabilities
                if search_term.lower()
                in (
                    f"{vuln['cveID']} {vuln['vendorProject']} {vuln['product']}"
                ).lower()
            ]

        if vendor_filter != "All":
            vulnerabilities = [
                vuln
                for vuln in vulnerabilities
                if vuln["vendorProject"].lower() == vendor_filter.lower()
            ]

        vulnerabilities = sorted(
            vulnerabilities,
            key=lambda x: x["dateAdded"],
            reverse=True,
        )

        filtered_count = len(vulnerabilities)
        vulnerabilities = vulnerabilities[:max_results]
        st.info(f"Showing {len(vulnerabilities)} of {filtered_count} vulnerabilities")

        for vuln in vulnerabilities:
            display_vulnerability(vuln)

    except Exception as e:
        st.error(f"Unable to load KEV data: {e}")


def display_quiz():
    page_header("🎓 Security Awareness Quiz", "Test your cybersecurity knowledge.")
    questions = [
        {
            "question": "Which password is the strongest?",
            "options": ["password123", "Summer2026", "T8#kP!2vX$qL", "qwerty"],
            "answer": "T8#kP!2vX$qL",
        },
        {
            "question": "What should you do if you receive a suspicious email?",
            "options": [
                "Open the attachment",
                "Click the link",
                "Report and delete it",
                "Reply to the sender",
            ],
            "answer": "Report and delete it",
        },
        {
            "question": "What does HTTPS provide?",
            "options": [
                "Encryption",
                "Faster internet",
                "Free websites",
                "Anonymous browsing",
            ],
            "answer": "Encryption",
        },
        {
            "question": "Which is a common phishing sign?",
            "options": [
                "Personalised greeting",
                "Urgent requests for action",
                "Company branding",
                "Grammar checked text",
            ],
            "answer": "Urgent requests for action",
        },
        {
            "question": "What should you do with software updates?",
            "options": [
                "Ignore them",
                "Install them promptly",
                "Disable them",
                "Only update once a year",
            ],
            "answer": "Install them promptly",
        },
    ]
    answers = []
    for i, q in enumerate(questions):
        st.subheader(f"Question {i + 1}")
        answers.append(st.radio(q["question"], q["options"], key=f"quiz{i}"))
    if st.button("Submit Quiz", key="security_quiz_submit"):
        score = 0
        for i, q in enumerate(questions):
            if answers[i] == q["answer"]:
                score += 1
        st.divider()
        st.metric("Score", f"{score}/{len(questions)}")
        if score == len(questions):
            st.success("Excellent! You got all answers correct.")
        elif score >= 3:
            st.warning("Good job! You have a solid understanding of cybersecurity.")
        else:
            st.error(
                "Keep learning! Review the questions and try again to improve your cybersecurity knowledge."
            )
        with st.expander("View Correct Answers"):
            for q in questions:
                st.write(f"✅ {q['question']}")
                st.caption(f"Correct Answer: {q['answer']}")


page = st.sidebar.selectbox(
    "Choose a section",
    [
        "🏠 Home",
        "🔑 Password Strength Checker",
        "🔐 Password Generator",
        "#️⃣ Hash Generator",
        "📂 Log Analyzer",
        "🌐 URL Checker",
        "📧 Phishing Detector",
        "🚨 KEV Catalog",
        "🎓 Security Awareness Quiz",
    ],
    index=[
        "🏠 Home",
        "🔑 Password Strength Checker",
        "🔐 Password Generator",
        "#️⃣ Hash Generator",
        "📂 Log Analyzer",
        "🌐 URL Checker",
        "📧 Phishing Detector",
        "🚨 KEV Catalog",
        "🎓 Security Awareness Quiz",
    ].index(st.session_state.page),
)
st.session_state.page = page
PAGES = {
    "🏠 Home": display_home,
    "🔑 Password Strength Checker": display_password,
    "🔐 Password Generator": display_generator,
    "#️⃣ Hash Generator": display_hash,
    "📂 Log Analyzer": display_log,
    "🌐 URL Checker": display_url,
    "📧 Phishing Detector": display_phishing,
    "🚨 KEV Catalog": display_kev,
    "🎓 Security Awareness Quiz": display_quiz,
}

PAGES[page]()
