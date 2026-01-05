# Python CLI Password Manager

This is a simple command-line password manager built with Python.  
It lets you securely store, view, delete, and generate passwords using a master password.

This project was built as a learning project to practice Python, file handling, hashing, encryption, and proper Git workflow.

---

## Features

- Master password protection
- Password hashing with salt
- Encryption and decryption using `cryptography.fernet`
- Store passwords locally in a JSON file
- Generate strong random passwords
- Simple and clear CLI interface

---

## Project Structure

password_manager/
├── main.py           # Main CLI entry point  
├── auth.py           # Master password setup and verification  
├── crypto_utils.py   # Encryption and decryption helpers  
├── storage.py        # Save and load passwords from JSON  
├── generator.py      # Password generator  
├── auth.json         # Stores master password hash (gitignored)  
├── passwords.json    # Stores encrypted passwords (gitignored)  
└── README.md  

---

## How It Works

- On first run, you create a master password
- The master password is hashed with a salt and stored securely
- All saved passwords are encrypted using a key derived from the master password
- Passwords are only decrypted when the correct master password is provided

Nothing is stored in plain text.

---

## How to Run

1. Clone the repository  
git clone https://github.com/your-username/python-password-manager.git

2. Go into the project folder  
cd python-password-manager

3. Install dependencies  
pip install cryptography

4. Run the app  
python main.py

---

## Notes

- This is a local-only password manager
- `auth.json` and `passwords.json` are ignored in Git to avoid leaking sensitive data
- This project focuses on functionality and learning, not UI design

---

## Future Improvements

- Add a graphical user interface (GUI)
- Improve user experience and error handling
- Export and import password data
- Better password search and filtering

---

## Why I Built This

I built this project to understand how password managers work internally and to improve my Python skills by building something practical instead of just following tutorials.

---

## Disclaimer

This project is for learning purposes.  
Do not use it as your main password manager for important accounts.
