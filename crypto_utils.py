import base64
import hashlib
from cryptography.fernet import Fernet


def derive_key(master_password: str, salt: bytes) -> bytes:
    """
    Create a stable encryption key from the master password.
    The same password + salt will always produce the same key.
    """
    password_bytes = master_password.encode("utf-8")

    key = hashlib.pbkdf2_hmac(
        "sha256",
        password_bytes,
        salt,
        100_000
    )

    return base64.urlsafe_b64encode(key)


def encrypt_text(text: str, key: bytes) -> str:
    """
    Encrypt plain text and return it as a string.
    """
    fernet = Fernet(key)
    encrypted_bytes = fernet.encrypt(text.encode("utf-8"))
    return encrypted_bytes.decode("utf-8")


def decrypt_text(encrypted_text: str, key: bytes) -> str:
    """
    Decrypt encrypted text back to plain text.
    """
    fernet = Fernet(key)
    decrypted_bytes = fernet.decrypt(encrypted_text.encode("utf-8"))
    return decrypted_bytes.decode("utf-8")
