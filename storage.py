# storage.py
import json
import os

PASSWORD_FILE = "passwords.json"


def load_passwords() -> dict:
    """
    Load passwords from the JSON file.
    If the file does not exist or is empty/corrupted, return an empty dictionary.
    """
    if not os.path.exists(PASSWORD_FILE):
        return {}

    try:
        with open(PASSWORD_FILE, "r") as file:
            data = json.load(file)
            # Ensure data is a dictionary
            if isinstance(data, dict):
                return data
            else:
                return {}
    except json.JSONDecodeError:
        # File is empty or invalid JSON
        return {}


def save_passwords(data: dict):
    """
    Save the password dictionary to the JSON file.
    """
    with open(PASSWORD_FILE, "w") as file:
        json.dump(data, file, indent=4)


def add_entry(service: str, username: str, password: str):
    """
    Add or update a password entry in storage.
    """
    data = load_passwords()

    data[service] = {
        "username": username,
        "password": password
    }

    save_passwords(data)


def delete_entry(service: str) -> bool:
    """
    Delete a stored password.
    Returns True if deleted, False if not found.
    """
    data = load_passwords()

    if service not in data:
        return False

    del data[service]
    save_passwords(data)
    return True
