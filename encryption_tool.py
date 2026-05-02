import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import base64
import hashlib
import os

def check_strength(password):
    if len(password) < 6:
        return "Weak ❌"
    elif password.isalpha() or password.isdigit():
        return "Medium ⚠️"
    else:
        return "Strong ✅"
def update_strength(event):
         pwd = entry.get()
         strength = check_strength(pwd)
         strength_label.config(text="Strength: " + strength)

selected_file = ""

def generate_key(password):
    key = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(key)

def choose_file():
    global selected_file
    selected_file = filedialog.askopenfilename()
    if selected_file:
        file_label.config(text="Selected: " + os.path.basename(selected_file))

def encrypt_file():
    password = entry.get()

    if not selected_file or not password:
        messagebox.showerror("Error", "Select file and enter password")
        return

    key = generate_key(password)
    f = Fernet(key)

    with open(selected_file, "rb") as file:
        data = file.read()

    encrypted = f.encrypt(data)

    with open(selected_file + ".enc", "wb") as file:
        file.write(encrypted)

    messagebox.showinfo("Success", f"{os.path.basename(selected_file)} Encrypted Successfully!")

def decrypt_file():
    password = entry.get()

    if not selected_file or not password:
        messagebox.showerror("Error", "Select file and enter password")
        return

    key = generate_key(password)
    f = Fernet(key)

    try:
        with open(selected_file, "rb") as file:
            data = file.read()

        decrypted = f.decrypt(data)

        with open(selected_file.replace(".enc", ""), "wb") as file:
            file.write(decrypted)

        messagebox.showinfo("Success", f"{os.path.basename(selected_file)} Decrypted Successfully!")

    except:
        messagebox.showerror("Error", "Wrong password or file!")

root = tk.Tk()
root.title("Secure File Encryption Tool")
root.geometry("450x300")
root.configure(bg="#1e1e1e")

tk.Label(root, text="File Encryption Tool", font=("Arial", 16, "bold"), fg="white", bg="#1e1e1e").pack(pady=10)

tk.Button(root, text="Choose File", command=choose_file, bg="#444", fg="white").pack(pady=5)

file_label = tk.Label(root, text="No file selected", fg="white", bg="#1e1e1e")
file_label.pack(pady=5)

tk.Label(root, text="Enter Password:", fg="white", bg="#1e1e1e").pack(pady=5)

entry = tk.Entry(root, show="*", width=30)
entry.pack(pady=5)
entry.bind("<KeyRelease>", update_strength)

strength_label = tk.Label(root, text="Strength: ", fg="white", bg="#1e1e1e")
strength_label.pack(pady=5)

tk.Button(root, text="Encrypt File", command=encrypt_file, bg="green", fg="white", width=20).pack(pady=10)
tk.Button(root, text="Decrypt File", command=decrypt_file, bg="blue", fg="white", width=20).pack(pady=5)

root.mainloop()