import os, json, base64, getpass
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.fernet import Fernet

VAULT_FILE = "vault.json"

# Convert master password -> encryption key
def derive_key(master_password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=390000,
    )
    return base64.urlsafe_b64encode(kdf.derive(master_password.encode()))

# Load vault.json if exists, else create a new one
def load_vault():
    if not os.path.exists(VAULT_FILE):
        return {"salt": base64.b64encode(os.urandom(16)).decode(), "data": {}}
    with open(VAULT_FILE, "r") as f:
        return json.load(f)

# Save vault.json
def save_vault(vault):
    with open(VAULT_FILE, "w") as f:
        json.dump(vault, f, indent=4)

def main():
    vault = load_vault()
    salt = base64.b64decode(vault["salt"])
    master_password = getpass.getpass("Enter master password: ")
    key = derive_key(master_password, salt)
    fernet = Fernet(key)

    while True:
        print("\n1. Add credential\n2. Retrieve credential\n3. List accounts\n4. Exit")
        choice = input("Choose option: ")

        if choice == "1":
            account = input("Account name: ")
            username = input("Username: ")
            password = getpass.getpass("Password: ")
            vault["data"][account] = fernet.encrypt(f"{username}:{password}".encode()).decode()
            save_vault(vault)
            print("✅ Saved securely!")

        elif choice == "2":
            account = input("Account name: ")
            if account in vault["data"]:
                decrypted = fernet.decrypt(vault["data"][account].encode()).decode()
                user, pwd = decrypted.split(":")
                print(f"🔓 Username: {user}, Password: {pwd}")
            else:
                print("❌ Not found.")

        elif choice == "3":
            print("Accounts:", ", ".join(vault["data"].keys()) or "No accounts")

        elif choice == "4":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
