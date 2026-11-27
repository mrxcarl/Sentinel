# JethroTeK Sentinel

A sleek, high-tech, and fully encrypted password vault designed for maximum security and ease of use.

## Features
- **Master Password Protection**: Access is granted only via a master password that derives a unique encryption key.
- **AES Encryption**: All passwords are encrypted using the industry-standard Fernet (AES-128) protocol.
- **Modern GUI**: A professional dark-mode interface built with `customtkinter`.
- **Convenience Tools**: One-click "Copy to Clipboard" and a dynamic service selection dropdown.
- **Secure Deletion**: Requires re-authentication of the master password before any entry is removed.

## Installation
1. Ensure you have Python 3.10+ installed.
2. Install the required dependencies:
   ```bash
   pip install customtkinter cryptography pyperclip
   ```

## Usage
1. **Run the application**:
   ```bash
   python3 password_vault/sentinel.py
   ```
2. **First Run**: Upon launching for the first time, the app will prompt you for a Master Password. This password will be used to generate your unique encryption key. **Do not lose this password!**
3. **Adding a Password**:
   - Enter the service name (e.g., Netflix) in the service field.
   - Enter your username and password.
   - Click **Save to Vault**.
4. **Retrieving a Password**:
   - Select the service from the dropdown menu.
   - Click **Retrieve Password** to view the credentials in the results box.
   - Click **Copy Password to Clipboard** to copy the password instantly.
5. **Deleting an Entry**:
   - Select the service from the dropdown.
   - Click **Delete Entry**.
   - A pop-up will appear; re-enter your Master Password to confirm the deletion.

## Security Notes
- **Local Storage**: Your data is stored locally in `passwords.json`.
- **Salt File**: A `salt.bin` file is generated automatically to ensure your encryption keys are unique and resistant to rainbow table attacks.
- **Safety**: Never share your `passwords.json` or `salt.bin` files with anyone.
