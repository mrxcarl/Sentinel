# JethroTeK Sentinel

A sleek, high-tech, and fully encrypted password vault designed for maximum security and ease of use. 

**JethroTeK Sentinel** provides a fortress-like security layer for your sensitive credentials, ensuring that only you can access your secrets.

## 🛡️ Features
- **Master Password Protection**: Access is restricted until you provide the correct master key, which derives a unique encryption key for your session.
- **AES Encryption**: All passwords are encrypted using the industry-standard Fernet (AES-128) protocol.
- **Modern Dark-Mode GUI**: A professional, polished user interface built with `customtkinter`.
- **One-Click Clipboard**: Quickly copy decrypted passwords to your clipboard with a single button click.
- **Smart Service Selection**: A dynamic dropdown menu that automatically updates as you add or remove services.
- **Secure Deletion**: An extra layer of security requires re-entering your master password before any entry is permanently removed.

## 🚀 Installation
1. **Prerequisites**: Ensure you have Python 3.10+ installed on your system.
2. **Clone/Download**: Place the project files in your desired directory.
3. **Install Dependencies**:
   Open your terminal/command prompt in the project folder and run:
   ```bash
   pip install customtkinter cryptography pyperclip
   ```

## 📖 Usage Instructions

### 1. Initial Launch
- Run the application:
  ```bash
  python3 password_vault/sentinel.py
  ```
- **First Run**: You will be prompted for a **Master Password**. Choose a strong password. This password is the "key" to your vault. **Do not lose it!**

### 2. Adding a New Service
- Select **"New Entry"** from the dropdown menu.
- The input fields will unlock. Enter the **Service Name** (e.g., "Gmail"), **Username**, and **Password**.
- Click **Save to Vault**. The service will now appear in the dropdown list.

### 3. Retrieving a Password
- Select the desired service from the **Dropdown Menu**.
- Click **Retrieve Password**. The details will appear in the results box.
- Click **Copy Password to Clipboard** to copy it instantly.

### 4. Deleting a Service
- Select the service you wish to remove from the dropdown.
- Click **Delete Entry**.
- A confirmation popup will appear. Re-enter your **Master Password** to finalize the deletion.

## 🔐 Security & Privacy
- **Local Storage**: Your data stays on your machine in `passwords.json`. No data is sent to the cloud.
- **Salt File**: A `salt.bin` file is automatically generated to ensure your encryption is unique and secure against common attacks.
- **Safety**: Never share your `passwords.json` or `salt.bin` files with anyone.

---
*Developed by JethroTeK*
