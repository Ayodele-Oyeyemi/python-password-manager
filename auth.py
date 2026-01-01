import os
import json
import hashlib
import getpass

AUTH_FILE = "auth.json"


def hash_password(password: str, salt: bytes) -> str:
    """
    Hash the master password using SHA-256 + salt.
    """
    pwd_bytes = password.encode("utf-8")
    return hashlib.sha256(salt + pwd_bytes).hexdigest()


def master_password_exists() -> bool:
    """
    Check if a master password has already been set.
    """
    return os.path.exists(AUTH_FILE)


def set_master_password():
    """
    Run only on first launch.
    Asks user to create and confirm a master password.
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

    salt = os.urandom(16)
    password_hash = hash_password(password, salt)

    data = {
        "salt": salt.hex(),
        "password_hash": password_hash
    }

    with open(AUTH_FILE, "w") as file:
        json.dump(data, file)

    print("Master password set successfully.\n")


def verify_master_password() -> bool:
    """
    Verify user-entered master password against stored hash.
    """
    if not master_password_exists():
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
