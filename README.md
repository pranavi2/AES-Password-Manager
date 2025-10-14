🔐 AES Password Manager

A simple and secure password manager built with Python that uses AES encryption (via the cryptography library) to store and retrieve passwords safely.

🧠 Overview

In today’s AI-driven world, password breaches are common. Remembering multiple complex passwords is difficult, so I created this tool to securely encrypt and store credentials locally using AES (Advanced Encryption Standard).

⚙️ Features

AES-256 Encryption for password confidentiality

PBKDF2-HMAC key derivation for strong hashing

Vault storage in JSON format for easy management

Command-line interface (CLI) for quick use

Secure password retrieval after master key authentication

🧩 How It Works

User sets a master password, which is used to derive an encryption key.

The password vault (vault.json) is created or updated with encrypted entries.

Passwords are encrypted/decrypted in memory using the Fernet API.

🧱 Tech Stack

Language: Python

Libraries: cryptography, json, base64, getpass

Security Techniques: AES-256, PBKDF2-HMAC, Fernet

🚀 Run Locally
git clone https://github.com/pranavi2/AES-Password-Manager.git
cd AES-Password-Manager
python password_manager.py

📘 Example Usage
Enter master password: ********
1. Add a new password
2. Retrieve existing password
3. Exit

🔒 Key Concepts

AES (Advanced Encryption Standard): Symmetric encryption algorithm used by industries and governments for data protection.

PBKDF2: Strengthens weak passwords by applying hashing multiple times with a salt.

Fernet: Ensures that data cannot be manipulated or read without the encryption key.

🧑‍💻 Author

Pranavi Toorpu
AWS Certified Cloud Practitioner | Cloud & Cybersecurity Enthusiast
📎 GitHub
 | LinkedIn
