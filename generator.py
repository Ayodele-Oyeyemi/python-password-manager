# generator.py

import random
import string

def generate_password(length=16):
    """
    Generate a random password using letters, digits, and symbols.
    """
    if length < 8:
        raise ValueError("Password length must be at least 8 characters")

    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    return password
