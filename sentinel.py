import customtkinter as ctk
from tkinter import messagebox
import json
import os
import base64
import pyperclip
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# Configuration
DATA_FILE = 'passwords.json'
SALT_FILE = 'salt.bin'

class PasswordVaultGUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("JethroTeK Sentinel")
        self.geometry("800x800")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.fernet = None
        self.passwords = {}
        self.salt = b''

        self.setup_login_ui()
        self.check_initial_setup()

    def setup_login_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)

        self.title_label = ctk.CTkLabel(self.main_frame, text="JethroTeK Sentinel", font=("Roboto", 24, "bold"))
        self.title_label.grid(row=0, column=0, pady=20)

        self.login_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.login_frame.grid(row=1, column=0, pady=10)
        
        self.master_pw_entry = ctk.CTkEntry(self.login_frame, placeholder_text="Enter Master Password", show="*")
        self.master_pw_entry.grid(row=0, column=0, padx=10, pady=10)
        
        self.login_btn = ctk.CTkButton(self.login_frame, text="Unlock Vault", command=self.unlock_vault)
        self.login_btn.grid(row=0, column=1, padx=10, pady=10)

    def setup_main_ui(self):
        self.login_frame.grid_forget()

        self.vault_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.vault_frame.grid(row=1, column=0, pady=10, sticky="nsew")
        self.vault_frame.grid_columnconfigure(0, weight=1)
        
        self.list_label = ctk.CTkLabel(self.vault_frame, text="Select a Service:", font=("Roboto", 14, "bold"))
        self.list_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
        
        # Dropdown for existing services
        self.service_dropdown = ctk.CTkOptionMenu(self.vault_frame, values=["New Entry"], command=self.on_service_select)
        self.service_dropdown.grid(row=1, column=0, padx=10, pady=5, sticky="ew")
        
        # Input field for the service name (enabled only for "New Entry")
        self.service_name_entry = ctk.CTkEntry(self.vault_frame, placeholder_text="Type New Service Name")
        self.service_name_entry.grid(row=2, column=0, padx=10, pady=5, sticky="ew")
        
        self.user_entry = ctk.CTkEntry(self.vault_frame, placeholder_text="Username")
        self.user_entry.grid(row=3, column=0, padx=10, pady=5, sticky="ew")
        
        self.pass_entry = ctk.CTkEntry(self.vault_frame, placeholder_text="Password", show="*")
        self.pass_entry.grid(row=4, column=0, padx=10, pady=5, sticky="ew")
        
        self.add_btn = ctk.CTkButton(self.vault_frame, text="Save to Vault", command=self.save_password)
        self.add_btn.grid(row=5, column=0, padx=10, pady=10)

        self.results_box = ctk.CTkTextbox(self.vault_frame, height=150)
        self.results_box.grid(row=6, column=0, padx=10, pady=10, sticky="nsew")
        self.vault_frame.grid_rowconfigure(6, weight=1)

        self.get_btn = ctk.CTkButton(self.vault_frame, text="Retrieve Password", command=self.get_password)
        self.get_btn.grid(row=7, column=0, padx=10, pady=5)

        self.copy_btn = ctk.CTkButton(self.vault_frame, text="Copy Password to Clipboard", command=self.copy_to_clipboard)
        self.copy_btn.grid(row=8, column=0, padx=10, pady=5)

        self.delete_btn = ctk.CTkButton(self.vault_frame, text="Delete Entry", fg_color="#d35400", hover_color="#e67e22", command=self.request_delete_auth)
        self.delete_btn.grid(row=9, column=0, padx=10, pady=5)

    def derive_key(self, password: str, salt: bytes) -> bytes:
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        return key

    def check_initial_setup(self):
        if not os.path.exists(SALT_FILE):
            with open(SALT_FILE, 'wb') as f:
                f.write(os.urandom(16))
        
        with open(SALT_FILE, 'rb') as f:
            self.salt = f.read()

    def update_service_dropdown(self):
        if not self.passwords:
            self.service_dropdown.configure(values=["New Entry"])
            self.service_dropdown.set("New Entry")
        else:
            sorted_services = sorted(list(self.passwords.keys()))
            options = ["New Entry"] + sorted_services
            self.service_dropdown.configure(values=options)
            self.service_dropdown.set("New Entry")

    def on_service_select(self, choice):
        if choice == "New Entry":
            self.service_name_entry.configure(state="normal")
            self.user_entry.configure(state="normal")
            self.pass_entry.configure(state="normal")
        else:
            self.service_name_entry.configure(state="disabled")
            self.user_entry.configure(state="disabled")
            self.pass_entry.configure(state="disabled")
            # Set the name in the entry for clarity
            self.service_name_entry.configure(state="normal")
            self.service_name_entry.delete(0, 'end')
            self.service_name_entry.insert(0, choice)
            self.service_name_entry.configure(state="disabled")

    def unlock_vault(self):
        password = self.master_pw_entry.get()
        if not password:
            messagebox.showwarning("Error", "Please enter a master password.")
            return
        
        try:
            key = self.derive_key(password, self.salt)
            self.fernet = Fernet(key)
            
            if os.path.exists(DATA_FILE):
                with open(DATA_FILE, 'r') as f:
                    self.passwords = json.load(f)
                
                # Test if key is correct
                test_service = list(self.passwords.keys())[0]
                encrypted_val = self.passwords[test_service]['password']
                self.fernet.decrypt(encrypted_val.encode())
                
                self.setup_main_ui()
                self.update_service_dropdown()
                messagebox.showinfo("Success", "Vault Unlocked!")
            else:
                messagebox.showinfo("Success", "Vault is empty, but unlocked.")
                self.setup_main_ui()
                self.update_service_dropdown()
        except Exception:
            messagebox.showerror("Error", "Invalid Master Password.")

    def save_password(self):
        if not self.fernet:
            messagebox.showerror("Error", "Vault is locked.")
            return

        service = self.service_name_entry.get()
        username = self.user_entry.get()
        password = self.pass_entry.get()

        if service and username and password:
            encrypted = self.fernet.encrypt(password.encode()).decode()
            self.passwords[service] = {
                "username": username,
                "password": encrypted
            }
            with open(DATA_FILE, 'w') as f:
                json.dump(self.passwords, f, indent=4)
            
            messagebox.showinfo("Success", f"Saved {service}!")
            self.user_entry.delete(0, 'end')
            self.pass_entry.delete(0, 'end')
            self.update_service_dropdown()
        else:
            messagebox.showwarning("Error", "Please fill in all fields.")

    def get_password(self):
        if not self.fernet:
            messagebox.showerror("Error", "Vault is locked.")
            return
        
        service = self.service_name_entry.get()
        if service in self.passwords:
            data = self.passwords[service]
            decrypted = self.fernet.decrypt(data['password'].encode()).decode()
            self.results_box.delete("1.0", "end")
            self.results_box.insert("1.0", f"Service: {service}\nUser: {data['username']}\nPass: {decrypted}")
        else:
            messagebox.showwarning("Not Found", "Service not found in vault.")

    def copy_to_clipboard(self):
        if not self.fernet:
            messagebox.showerror("Error", "Vault is locked.")
            return
        
        service = self.service_name_entry.get()
        if service in self.passwords:
            data = self.passwords[service]
            decrypted = self.fernet.decrypt(data['password'].encode()).decode()
            pyperclip.copy(decrypted)
            messagebox.showinfo("Copied", f"Password for {service} copied to clipboard!")
        else:
            messagebox.showwarning("Error", "Please select a valid service first.")

    def request_delete_auth(self):
        service = self.service_name_entry.get()
        if service not in self.passwords:
            messagebox.showwarning("Error", "Service not found in vault.")
            return

        delete_win = ctk.CTkToplevel(self)
        delete_win.title("Delete Confirmation")
        delete_win.geometry("300x200")
        delete_win.attributes("-topmost", True)
        
        label = ctk.CTkLabel(delete_win, text=f"Confirm deletion of {service}?")
        label.pack(pady=10)
        
        pw_entry = ctk.CTkEntry(delete_win, placeholder_text="Master Password", show="*")
        pw_entry.pack(pady=10)
        
        def confirm_delete():
            pw = pw_entry.get()
            try:
                key = self.derive_key(pw, self.salt)
                test_fernet = Fernet(key)
                # Test with a known entry
                test_service = list(self.passwords.keys())[0]
                test_fernet.decrypt(self.passwords[test_service]['password'].encode())
                
                del self.passwords[service]
                with open(DATA_FILE, 'w') as f:
                    json.dump(self.passwords, f, indent=4)
                
                self.results_box.delete("1.0", "end")
                messagebox.showinfo("Success", f"Entry for {service} deleted.")
                delete_win.destroy()
                self.update_service_dropdown()
            except:
                messagebox.showerror("Error", "Incorrect Master Password.")
        
        ctk.CTkButton(delete_win, text="Confirm Delete", command=confirm_delete).pack(pady=10)
        delete_win.mainloop()

if __name__ == "__main__":
    app = PasswordVaultGUI()
    app.mainloop()
