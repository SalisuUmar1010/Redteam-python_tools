# 🛡️ RedTeam Python Toolkit (Termux Edition)

A collection of lightweight Python security auditing, reconnaissance, and penetration testing utilities built and tested in **Termux (Android/Linux)** for educational and authorized security assessments.

**Author:** Salisu Umar (`SalisuUmar1010`)

---

## 📂 Included Tools Overview

### 🔍 Reconnaissance & OSINT
* **`subdomain_finder.py` / `sub_hunter.py`** – Enumerates active subdomains for a target domain.
* **`port_scanner.py` / `scanner.py`** – Scans target hosts for open TCP ports and running services.
* **`banner_grabber.py`** – Retrieves service banners to identify software versions.
* **`dir_buster.py`** – Discovers hidden directories and files on web servers.
* **`exif_hunter.py`** – Extracts embedded ASCII/EXIF metadata strings from image and media files.

### 🌐 Web & API Security Auditing
* **`headers_audit.py`** – Checks HTTP response headers for missing security configurations.
* **`cors_scanner.py`** – Tests web endpoints for Cross-Origin Resource Sharing (CORS) misconfigurations.
* **`jwt_auditor.py`** – Decodes JSON Web Tokens (JWT) and flags insecure algorithms (e.g., `alg: none`) or missing expiration claims.
* **`sqli_scanner.py`** – Tests parameters for basic SQL Injection error responses.
* **`xss_scanner.py`** – Checks web inputs for reflected Cross-Site Scripting (XSS) behavior.

### 🔐 Cryptography, Payloads & Post-Exploitation
* **`hash_cracker.py` / `hash_id.py`** – Identifies hash types and performs offline dictionary comparisons.
* **`pass_gen.py`** – Generates strong, randomized passwords.
* **`shell_gen.py`** – Generates formatted Reverse Shell one-liners (Bash, Python, Netcat, PHP) for authorized lab testing.
* **`privesc_enum.py`** – Audits local Linux environment configurations for privilege escalation vectors.
* **`toolkit.py`** – Central CLI menu launcher for managing the suite.

---

## 🚀 Installation & Usage (Termux)

```bash
# 1. Clone the repository
git clone https://github.com

# 2. Navigate into the directory
cd Redteam-python_tools

# 3. Install required dependencies
pip install requests

# 4. Run the main launcher or any standalone script
python toolkit.py

