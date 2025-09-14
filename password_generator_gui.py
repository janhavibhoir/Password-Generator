import tkinter as tk
import random
import string
from tkinter import messagebox

def generate_password():
    try:
        length = int(entry_length.get())
        if length < 4:
            messagebox.showerror("Error", "Password length must be at least 4")
            return
        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))
        output_var.set(password)
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

# GUI setup
root = tk.Tk()
root.title("🔑 Password Generator")
root.geometry("400x250")
root.config(bg="#1e1f26")  # dark background

# Title
title = tk.Label(root, text="Random Password Generator", 
                 font=("Poppins", 16, "bold"), fg="#ffd369", bg="#1e1f26")
title.pack(pady=10)

# Input field
frame = tk.Frame(root, bg="#1e1f26")
frame.pack(pady=10)

tk.Label(frame, text="Password Length:", fg="white", bg="#1e1f26", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
entry_length = tk.Entry(frame, width=10, font=("Arial", 12))
entry_length.pack(side=tk.LEFT)

# Button
btn = tk.Button(root, text="Generate", font=("Arial", 12, "bold"),
                bg="#ff7eb3", fg="white", activebackground="#ff5e62",
                command=generate_password)
btn.pack(pady=10)

# Output
output_var = tk.StringVar()
output_label = tk.Entry(root, textvariable=output_var, font=("Arial", 12),
                        bg="#2b2d42", fg="white", justify="center", width=30)
output_label.pack(pady=10)

root.mainloop()
