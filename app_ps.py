import tkinter as tk
from tkinter import messagebox, filedialog
import psycopg2

# =========================
# 🔗 DATABASE CONNECTION
# =========================
conn = psycopg2.connect(
    host="localhost",
    database="product_sagem",
    user="postgres",
    password="1234"
)
cursor = conn.cursor()

current_user_id = None
current_project_id = None

# =========================
# 🔐 AUTH
# =========================
def register():
    username = entry_user.get()
    password = entry_pass.get()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (%s, %s)",
            (username, password)
        )
        conn.commit()
        messagebox.showinfo("Success", "Registered!")
    except Exception as e:
        conn.rollback()
        messagebox.showerror("Error", str(e))

def login():
    global current_user_id

    username = entry_user.get()
    password = entry_pass.get()

    cursor.execute(
        "SELECT id FROM users WHERE username=%s AND password=%s",
        (username, password)
    )
    user = cursor.fetchone()

    if user:
        current_user_id = user[0]
        open_dashboard()
    else:
        messagebox.showerror("Error", "Invalid login")

# =========================
# 📁 PROJECTS
# =========================
def create_project():
    name = project_entry.get()

    cursor.execute(
        "INSERT INTO projects (name, user_id) VALUES (%s, %s)",
        (name, current_user_id)
    )
    conn.commit()
    load_projects()

def load_projects():
    project_list.delete(0, tk.END)

    cursor.execute(
        "SELECT id, name FROM projects WHERE user_id=%s",
        (current_user_id,)
    )

    for row in cursor.fetchall():
        project_list.insert(tk.END, f"{row[0]} - {row[1]}")

def select_project(evt):
    global current_project_id
    selection = project_list.get(project_list.curselection())

    current_project_id = int(selection.split(" - ")[0])
    load_tasks()

# =========================
# 📊 TASKS (KANBAN)
# =========================
def add_task():
    title = task_entry.get()

    cursor.execute(
        "INSERT INTO tasks (title, status, project_id) VALUES (%s, %s, %s)",
        (title, "TODO", current_project_id)
    )
    conn.commit()
    load_tasks()

def move_task(task_id, new_status):
    cursor.execute(
        "UPDATE tasks SET status=%s WHERE id=%s",
        (new_status, task_id)
    )
    conn.commit()
    load_tasks()

def load_tasks():
    for frame in [todo_frame, doing_frame, done_frame]:
        for widget in frame.winfo_children():
            widget.destroy()

    cursor.execute(
        "SELECT id, title, status FROM tasks WHERE project_id=%s",
        (current_project_id,)
    )

    for task_id, title, status in cursor.fetchall():
        frame = {
            "TODO": todo_frame,
            "DOING": doing_frame,
            "DONE": done_frame
        }[status]

        tk.Label(frame, text=title).pack()

        if status != "DONE":
            next_status = "DOING" if status == "TODO" else "DONE"
            tk.Button(
                frame,
                text="→",
                command=lambda t=task_id, s=next_status: move_task(t, s)
            ).pack()

# =========================
# 📦 PRODUCTS
# =========================
def add_product():
    name = prod_name.get()
    ref = prod_ref.get()
    sn = prod_sn.get()
    ptype = prod_type.get()

    file_path = filedialog.askopenfilename()

    cursor.execute(
        """INSERT INTO products 
        (prod_name, ref, sn, prod_image, prod_type)
        VALUES (%s, %s, %s, %s, %s)""",
        (name, ref, sn, file_path, ptype)
    )
    conn.commit()

    messagebox.showinfo("Success", "Product added!")

# =========================
# 🖥️ UI
# =========================
root = tk.Tk()
root.title("Kanban + PostgreSQL App")

# LOGIN
entry_user = tk.Entry(root)
entry_user.pack()

entry_pass = tk.Entry(root, show="*")
entry_pass.pack()

tk.Button(root, text="Register", command=register).pack()
tk.Button(root, text="Login", command=login).pack()

# DASHBOARD
def open_dashboard():
    # Projects
    global project_entry, project_list
    project_entry = tk.Entry(root)
    project_entry.pack()

    tk.Button(root, text="Create Project", command=create_project).pack()

    project_list = tk.Listbox(root)
    project_list.pack()
    project_list.bind("<<ListboxSelect>>", select_project)

    load_projects()

    # Tasks
    global task_entry, todo_frame, doing_frame, done_frame

    task_entry = tk.Entry(root)
    task_entry.pack()

    tk.Button(root, text="Add Task", command=add_task).pack()

    board = tk.Frame(root)
    board.pack()

    todo_frame = tk.Frame(board)
    doing_frame = tk.Frame(board)
    done_frame = tk.Frame(board)

    todo_frame.pack(side="left", padx=10)
    doing_frame.pack(side="left", padx=10)
    done_frame.pack(side="left", padx=10)

    tk.Label(todo_frame, text="TODO").pack()
    tk.Label(doing_frame, text="DOING").pack()
    tk.Label(done_frame, text="DONE").pack()

    # Products
    global prod_name, prod_ref, prod_sn, prod_type

    prod_name = tk.Entry(root)
    prod_name.pack()

    prod_ref = tk.Entry(root)
    prod_ref.pack()

    prod_sn = tk.Entry(root)
    prod_sn.pack()

    prod_type = tk.StringVar(value="BBS")
    tk.OptionMenu(root, prod_type, "BBS", "AVS").pack()

    tk.Button(root, text="Add Product", command=add_product).pack()

root.mainloop()