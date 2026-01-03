import json
import os

PASSWORD_FILE = "passwords.json"


def load_passwords() -> dict:
    """
    Load passwords from file.
    If file does not exist, return empty dictionary.
    """
    if not os.path.exists(PASSWORD_FILE):
        return {}

    with open(PASSWORD_FILE, "r") as file:
        return json.load(file)


def save_passwords(data: dict):
    """
    Save password data to file.
    """
    with open(PASSWORD_FILE, "w") as file:
        json.dump(data, file, indent=4)


def add_entry(service: str, username: str, password: str):
    """
    Add or update a password entry.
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
