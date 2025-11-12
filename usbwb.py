import tkinter as tk
from tkinter import messagebox
import winreg
import ctypes

APP_NAME = "DFI USB Write Blocker - by broaliDev"

# Fungsi untuk mengecek apakah write protection aktif
def is_write_protected():
    try:
        key = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SYSTEM\\CurrentControlSet\\Control\\StorageDevicePolicies",
            0, winreg.KEY_READ
        )
        value, _ = winreg.QueryValueEx(key, "WriteProtect")
        winreg.CloseKey(key)
        return value == 1
    except FileNotFoundError:
        return False

# Fungsi untuk mengubah status write protection
def set_write_protection(status: bool):
    try:
        key = winreg.CreateKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SYSTEM\\CurrentControlSet\\Control\\StorageDevicePolicies"
        )
        winreg.SetValueEx(key, "WriteProtect", 0, winreg.REG_DWORD, 1 if status else 0)
        winreg.CloseKey(key)
        return True
    except PermissionError:
        messagebox.showerror("Akses Ditolak", "Jalankan aplikasi sebagai Administrator!")
        return False

# Fungsi tombol
def toggle_protection():
    current_state = is_write_protected()
    if current_state:
        if set_write_protection(False):
            update_ui(False)
    else:
        if set_write_protection(True):
            update_ui(True)

# Fungsi update tampilan UI
def update_ui(active: bool):
    if active:
        btn.config(text="DISABLE", bg="green", fg="white")
        status_label.config(
            text="USB WRITE BLOCKER AKTIF - READ ONLY USB DISK",
            fg="green"
        )
    else:
        btn.config(text="ENABLE", bg="red", fg="white")
        status_label.config(
            text="USB WRITE BLOCKER NON AKTIF",
            fg="red"
        )

# Fungsi untuk memastikan dijalankan sebagai admin
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

if not is_admin():
    messagebox.showwarning(
        "Izin Administrator Diperlukan",
        "Harap jalankan program sebagai Administrator agar bisa mengubah pengaturan USB!"
    )

# GUI
root = tk.Tk()
root.title(APP_NAME)
root.geometry("460x190")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(expand=True)

# 🔹 Label informasi tambahan di bagian atas
info_label = tk.Label(
    frame,
    text="⚠️  Work only for Removable Drive(DISK/FlashDrive/HDD)\nNot effective for External SSD / Fixed Disk",
    font=("Segoe UI", 9, "italic"),
    fg="#cccccc",
    bg="#1e1e1e",
    justify="center"
)
info_label.pack(pady=(10, 5))

status_label = tk.Label(
    frame,
    text="USB WRITE BLOCKER NON AKTIF",
    font=("Segoe UI", 11, "bold"),
    fg="red",
    bg="#1e1e1e"
)
status_label.pack(pady=10)

btn = tk.Button(
    frame,
    text="ENABLE",
    font=("Segoe UI", 11, "bold"),
    width=20,
    height=2,
    bg="red",
    fg="white",
    command=toggle_protection
)
btn.pack(pady=5)

# Set UI awal
update_ui(is_write_protected())

root.mainloop()
