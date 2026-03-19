import tkinter as tk
from tkinter import messagebox, filedialog
import sqlite3
from concurrent.futures import ThreadPoolExecutor
import asyncio

# 🔹 SQLite (temp storage)
conn_sqlite = sqlite3.connect("temp.db")
cursor_sqlite = conn_sqlite.cursor()

cursor_sqlite.execute("""
CREATE TABLE IF NOT EXISTS temp_files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    path TEXT
)
""")

executor = ThreadPoolExecutor(max_workers=2)

# 🔹 Fake user store (replace with PostgreSQL later)
users = {}

# ======================
# 🔐 LOGIN / REGISTER
# ======================
def register():
    username = entry_user.get()
    password = entry_pass.get()

    if username in users:
        messagebox.showerror("Error", "User exists")
    else:
        users[username] = password
        messagebox.showinfo("Success", "Registered!")

def login():
    username = entry_user.get()
    password = entry_pass.get()

    if users.get(username) == password:
        open_kanban()
    else:
        messagebox.showerror("Error", "Invalid login")

# ======================
# 📊 KANBAN BOARD
# ======================
tasks = {"TODO": [], "DOING": [], "DONE": []}

def add_task():
    title = task_entry.get()
    tasks["TODO"].append(title)
    refresh_board()

def move_task(status_from, status_to, index):
    task = tasks[status_from].pop(index)
    tasks[status_to].append(task)
    refresh_board()

def refresh_board():
    for widget in board_frame.winfo_children():
        widget.destroy()

    for col, items in tasks.items():
        frame = tk.Frame(board_frame)
        frame.pack(side="left", padx=10)

        tk.Label(frame, text=col).pack()

        for i, task in enumerate(items):
            tk.Label(frame, text=task).pack()
            if col != "DONE":
                tk.Button(frame, text="→", command=lambda c=col, idx=i: move_task(c, next_status(c), idx)).pack()

def next_status(current):
    return {"TODO": "DOING", "DOING": "DONE"}[current]

# ======================
# 📁 FILE UPLOAD (SQLite temp)
# ======================
def upload_file():
    file_path = filedialog.askopenfilename()
    if file_path:
        cursor_sqlite.execute(
            "INSERT INTO temp_files (filename, path) VALUES (?, ?)",
            (file_path.split("/")[-1], file_path)
        )
        conn_sqlite.commit()
        messagebox.showinfo("Uploaded", file_path)

# ======================
# ⚡ THREAD + ASYNC
# ======================
def long_task():
    import time
    time.sleep(3)
    print("Task done")

def run_thread():
    executor.submit(long_task)

async def async_task():
    await asyncio.sleep(2)
    print("Async done")

def run_async():
    asyncio.run(async_task())

# ======================
# 🖥️ UI
# ======================
root = tk.Tk()
root.title("Kanban App")

# Login UI
entry_user = tk.Entry(root)
entry_user.pack()

entry_pass = tk.Entry(root, show="*")
entry_pass.pack()

tk.Button(root, text="Register", command=register).pack()
tk.Button(root, text="Login", command=login).pack()

# Kanban UI
board_frame = tk.Frame(root)
task_entry = tk.Entry(root)

def open_kanban():
    task_entry.pack()
    tk.Button(root, text="Add Task", command=add_task).pack()
    tk.Button(root, text="Upload File", command=upload_file).pack()
    tk.Button(root, text="Run Thread", command=run_thread).pack()
    tk.Button(root, text="Run Async", command=run_async).pack()
    board_frame.pack()
    refresh_board()

root.mainloop()