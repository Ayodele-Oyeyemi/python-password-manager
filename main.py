# main.py
from auth import verify_master_password, set_master_password, get_master_password_salt
from crypto_utils import derive_key, encrypt_text, decrypt_text
from storage import load_passwords, save_passwords, add_entry, delete_entry
from generator import generate_password

# Check if master password exists; if not, set it
if not verify_master_password():
    print("No master password found. Let's set one up.")
    set_master_password()

# Load passwords from storage
passwords = load_passwords()

def main_menu():
    while True:
        print("\n--- PASSWORD MANAGER ---")
        print("1. Add password")
        print("2. View passwords")
        print("3. Delete password")
        print("4. Generate password")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            # Add a password manually
            service = input("Enter service name: ")
            username = input("Enter username: ")
            password = input("Enter password: ")

            master_password = input("Enter master password to encrypt: ")
            salt = get_master_password_salt()
            key = derive_key(master_password, salt=salt)
            encrypted_password = encrypt_text(password, key)
            add_entry(service, username, encrypted_password)
            print(f"Password for {service} saved successfully!")

        elif choice == "2":
            # View saved passwords
            if not passwords:
                print("No passwords stored yet.")
                continue

            master_password = input("Enter master password to decrypt: ")
            salt = get_master_password_salt()
            key = derive_key(master_password, salt=salt)

            print("\nStored Passwords:")
            for service, data in passwords.items():
                try:
                    decrypted_password = decrypt_text(data["password"], key)
                    print(f"{service} - {data['username']} - {decrypted_password}")
                except:
                    print(f"{service} - Unable to decrypt (wrong master password?)")

        elif choice == "3":
            # Delete a password entry
            service = input("Enter service name to delete: ")
            confirm = input(f"Are you sure you want to delete {service}? (y/n): ").strip().lower()
            if confirm == "y":
                delete_entry(service)
                print(f"{service} deleted successfully!")
            else:
                print("Deletion canceled.")

        elif choice == "4":
            # Generate a new password
            try:
                length_input = input("Enter password length (default 16): ").strip()
                length = int(length_input) if length_input else 16
                password = generate_password(length)
                print(f"Generated password: {password}")

                use = input("Use this password for a new entry? (y/n): ").strip().lower()
                if use == "y":
                    service = input("Enter service name: ")
                    username = input("Enter username: ")
                    master_password = input("Enter master password to encrypt: ")
                    salt = get_master_password_salt()
                    key = derive_key(master_password, salt=salt)
                    encrypted_password = encrypt_text(password, key)
                    add_entry(service, username, encrypted_password)
                    print("Password saved successfully!")
                else:
                    print("Password discarded.")
            except ValueError:
                print("Invalid length. Must be a number >= 8.")

        elif choice == "5":
            print("Exiting password manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()
