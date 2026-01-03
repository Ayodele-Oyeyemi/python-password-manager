# auth.py
import os
import json
import hashlib
import getpass

AUTH_FILE = "auth.json"


def hash_password(password: str, salt: bytes) -> str:
    """
    Hash the master password using SHA-256 with a salt.
    """
    return hashlib.sha256(salt + password.encode("utf-8")).hexdigest()


def master_password_exists() -> bool:
    """
    Check if the master password file exists.
    """
    return os.path.exists(AUTH_FILE)


def set_master_password():
    """
    Run on first launch.
    Ask the user to create and confirm a master password.
    Save the password hash and salt to auth.json.
    """
    print("=== First Time Setup ===")

    while True:
        password = getpass.getpass("Create master password: ")
        confirm = getpass.getpass("Confirm master password: ")

        if password != confirm:
            print("Passwords do not match. Try again.\n")
            continue

        if len(password) < 8:
            print("Password must be at least 8 characters.\n")
            continue

        break

    # Generate a random 16-byte salt
    salt = os.urandom(16)
    password_hash = hash_password(password, salt)

    # Save hash and salt as hex
    data = {
        "salt": salt.hex(),
        "password_hash": password_hash
    }

    with open(AUTH_FILE, "w") as file:
        json.dump(data, file)

    print("Master password set successfully.\n")


def verify_master_password() -> bool:
    """
    Ask the user to enter the master password.
    Return True if it matches the stored hash, False otherwise.
    """
    if not master_password_exists():
        # If auth.json doesn't exist, set master password
        set_master_password()
        return True

    with open(AUTH_FILE, "r") as file:
        data = json.load(file)

    salt = bytes.fromhex(data["salt"])
    stored_hash = data["password_hash"]

    password = getpass.getpass("Enter master password: ")
    password_hash = hash_password(password, salt)

    if password_hash == stored_hash:
        print("Access granted.\n")
        return True
    else:
        print("Incorrect master password.\n")
        return False


def get_master_password_salt() -> bytes:
    """
    Returns the salt used for the master password as bytes.
    This is needed to derive encryption keys for stored passwords.
    """
    if not master_password_exists():
        # If no master password, set it first
        set_master_password()

    with open(AUTH_FILE, "r") as file:
        data = json.load(file)

    return bytes.fromhex(data["salt"])
