import tkinter as tk
from tkinter import filedialog, messagebox

from encrypt import encrypt_image
from decrypt import decrypt_image

# Create Window
window = tk.Tk()
window.title("Pixel Image Encryption")
window.geometry("400x300")

image_path = ""

# Upload Image
def upload_image():
    global image_path
    image_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if image_path:
        messagebox.showinfo("Success", "Image Uploaded Successfully!")

# Encrypt Image
def encrypt():
    if image_path == "":
        messagebox.showerror("Error", "Please Upload an Image First")
        return

    try:
        key = int(key_entry.get())

        encrypt_image(
            image_path,
            "images/encrypted.png",
            key
        )

        messagebox.showinfo("Done", "Image Encrypted!")

    except:
        messagebox.showerror("Error", "Enter a Valid Key")

# Decrypt Image
def decrypt():
    try:
        key = int(key_entry.get())

        decrypt_image(
            "images/encrypted.png",
            "images/decrypted.png",
            key
        )

        messagebox.showinfo("Done", "Image Decrypted!")

    except:
        messagebox.showerror("Error", "Encrypt Image First!")

# ---------- GUI ----------

title = tk.Label(
    window,
    text="Pixel Image Encryption",
    font=("Arial",16,"bold")
)
title.pack(pady=10)

upload_btn = tk.Button(
    window,
    text="Upload Image",
    command=upload_image,
    width=20
)
upload_btn.pack(pady=10)

key_label = tk.Label(window,text="Enter Secret Key")
key_label.pack()

key_entry = tk.Entry(window)
key_entry.pack(pady=5)

encrypt_btn = tk.Button(
    window,
    text="Encrypt",
    command=encrypt,
    width=20,
    bg="green",
    fg="white"
)
encrypt_btn.pack(pady=10)

decrypt_btn = tk.Button(
    window,
    text="Decrypt",
    command=decrypt,
    width=20,
    bg="blue",
    fg="white"
)
decrypt_btn.pack()

window.mainloop()