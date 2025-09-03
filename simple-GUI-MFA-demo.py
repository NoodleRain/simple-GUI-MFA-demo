import tkinter as tk
from tkinter import messagebox
import pyotp
import time

# Generate secret key for the user
secret = pyotp.random_base32()
totp = pyotp.TOTP(secret)

# Function to "send" MFA code to phone
def send_code():
    global current_code
    current_code = totp.now()
    phone_label.config(text=f"[PHONE] Your MFA code is: {current_code}")
    messagebox.showinfo("MFA Code Sent", "Code has been sent to your phone (simulated).")

# Function to verify code
def verify_code():
    user_input = code_entry.get()
    if totp.verify(user_input):
        messagebox.showinfo("Success", "✅ MFA Verified! Access Granted.")
    else:
        messagebox.showerror("Error", "❌ Invalid code! Access Denied.")

# Create GUI window
root = tk.Tk()
root.title("MFA Demo")

# Labels and buttons
intro_label = tk.Label(root, text="Simulated MFA Demo\nClick 'Send Code' to send code to your phone.", font=("Arial", 12))
intro_label.pack(pady=10)

send_button = tk.Button(root, text="Send Code", command=send_code)
send_button.pack(pady=5)

phone_label = tk.Label(root, text="", font=("Arial", 12), fg="blue")
phone_label.pack(pady=5)

code_label = tk.Label(root, text="Enter MFA code from your phone:")
code_label.pack(pady=5)

code_entry = tk.Entry(root)
code_entry.pack(pady=5)

verify_button = tk.Button(root, text="Verify Code", command=verify_code)
verify_button.pack(pady=10)

root.mainloop()
