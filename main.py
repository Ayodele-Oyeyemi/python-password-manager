import json
import getpass

from auth import verify_master_password
from crypto_utils import derive_key, encrypt_text, decrypt_text
from storage import load_passwords, add_entry, delete_entry


AUTH_FILE = "auth.json"


def get_encryption_key(master_password: str) -> bytes:
    """
    Load salt from auth.json and derive encryption key.
    """
    with open(AUTH_FILE, "r") as file:
        data = json.load(file)

    salt = bytes.fromhex(data["salt"])
    return derive_key(master_password, salt)


def show_menu():
    print("\n=== Password Manager ===")
    print("1. Add password")
    print("2. View password")
    print("3. Delete password")
    print("4. Exit")


def main():
    if not verify_master_password():
        return

    master_password = getpass.getpass("Re-enter master password to unlock vault: ")
    key = get_encryption_key(master_password)

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            service = input("Service name: ").strip()
            username = input("Username: ").strip()
            password = getpass.getpass("Password: ")

            enc_username = encrypt_text(username, key)
            enc_password = encrypt_text(password, key)

            add_entry(service, enc_username, enc_password)
            print("Password saved successfully.")

        elif choice == "2":
            service = input("Service name: ").strip()
            data = load_passwords()

            if service not in data:
                print("No password found for this service.")
                continue

            enc_username = data[service]["username"]
            enc_password = data[service]["password"]

            print("\nUsername:", decrypt_text(enc_username, key))
            print("Password:", decrypt_text(enc_password, key))

        elif choice == "3":
            service = input("Service name: ").strip()

            if delete_entry(service):
                print("Password deleted.")
            else:
                print("Service not found.")

        elif choice == "4":
            print("Goodbye 👋")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
