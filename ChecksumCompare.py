import tkinter as tk
from tkinter import filedialog, ttk
import hashlib
import os
import sys

BG_COLOR = "#E0FEFF"
GREEN = "#d4fcd4"
RED = "#fcd4d4"
WHITE = "white"

def resourse_path(relative):
    try:
        base = sys._MEIPASS

    except AttributeError:
        base = os.path.abspath(".")
    return os.path.join(base, relative)

def sha256_bytes(data: bytes):
    return hashlib.sha256(data).hexdigest()

def sha256_file(path):
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                h.update(chunk)
        return h.hexdigest()
    except Exception:
        return None


root = tk.Tk()
root.iconbitmap(resourse_path("compr.ico"))
root.title("SHA-256 Checksum Comparator")
root.geometry("900x600")
root.configure(bg=BG_COLOR)
root.resizable(False, False)

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both")


file_tab = tk.Frame(notebook, bg=BG_COLOR)
notebook.add(file_tab, text="File Comparator")

def browse(entry):
    path = filedialog.askopenfilename()
    if path:
        entry.delete(0, tk.END)
        entry.insert(0, path)
        update_file_compare()

def update_file_compare():
    f1 = verified_entry.get()
    f2 = compare_entry.get()

    h1 = sha256_file(f1) if os.path.exists(f1) else None
    h2 = sha256_file(f2) if os.path.exists(f2) else None

    file_hash_1.set(h1 or "")
    file_hash_2.set(h2 or "")

    if h1 and h2:
        color = GREEN if h1 == h2 else RED
    else:
        color = WHITE

    for w in (verified_entry, compare_entry,
              file_hash_entry_1, file_hash_entry_2):
        w.config(bg=color)

    root.after(1000, update_file_compare)

tk.Label(file_tab, text="File 1", bg=BG_COLOR).pack(pady=5)
verified_entry = tk.Entry(file_tab, width=100)
verified_entry.pack()
tk.Button(file_tab, text="Browse", command=lambda: browse(verified_entry)).pack()

tk.Label(file_tab, text="File 2", bg=BG_COLOR).pack(pady=5)
compare_entry = tk.Entry(file_tab, width=100)
compare_entry.pack()
tk.Button(file_tab, text="Browse", command=lambda: browse(compare_entry)).pack()

file_hash_1 = tk.StringVar()
file_hash_2 = tk.StringVar()

tk.Label(file_tab, text="File 1 SHA-256", bg=BG_COLOR).pack(pady=5)
file_hash_entry_1 = tk.Entry(file_tab, textvariable=file_hash_1, width=120, state="readonly")
file_hash_entry_1.pack()

tk.Label(file_tab, text="File 2 SHA-256", bg=BG_COLOR).pack(pady=5)
file_hash_entry_2 = tk.Entry(file_tab, textvariable=file_hash_2, width=120, state="readonly")
file_hash_entry_2.pack()

update_file_compare()


string_tab = tk.Frame(notebook, bg=BG_COLOR)
notebook.add(string_tab, text="String Comparator")

def update_string_compare(event=None):
    s1 = text_1.get("1.0", tk.END).encode("utf-8")
    s2 = text_2.get("1.0", tk.END).encode("utf-8")

    h1 = sha256_bytes(s1)
    h2 = sha256_bytes(s2)

    string_hash_1.set(h1)
    string_hash_2.set(h2)

    if h1 == h2:
        color = GREEN
    else:
        color = RED

    for w in (text_1, text_2, str_hash_entry_1, str_hash_entry_2):
        w.config(bg=color)

# Text areas
tk.Label(string_tab, text="String A", bg=BG_COLOR).pack()
text_1 = tk.Text(string_tab, height=10, width=120)
text_1.pack(padx=5, pady=5)

tk.Label(string_tab, text="String B", bg=BG_COLOR).pack()
text_2 = tk.Text(string_tab, height=10, width=120)
text_2.pack(padx=5, pady=5)

# Bind auto-update
text_1.bind("<KeyRelease>", update_string_compare)
text_2.bind("<KeyRelease>", update_string_compare)

string_hash_1 = tk.StringVar()
string_hash_2 = tk.StringVar()

tk.Label(string_tab, text="SHA-256 (String A)", bg=BG_COLOR).pack()
str_hash_entry_1 = tk.Entry(string_tab, textvariable=string_hash_1, width=120, state="readonly")
str_hash_entry_1.pack()

tk.Label(string_tab, text="SHA-256 (String B)", bg=BG_COLOR).pack()
str_hash_entry_2 = tk.Entry(string_tab, textvariable=string_hash_2, width=120, state="readonly")
str_hash_entry_2.pack()

root.mainloop()
