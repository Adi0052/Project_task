import tkinter as tk
from tkinter import messagebox
from datetime import datetime

tasks = []

def add_task():
    task = entry.get()
    deadline = deadline_entry.get()
    if task:
        tasks.append({"task": task, "completed": False, "deadline": deadline})
        update_listbox()
        entry.delete(0, tk.END)
        deadline_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

def mark_done():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        tasks[index]["completed"] = True
        update_listbox()

def delete_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        tasks.pop(index)
        update_listbox()

def update_listbox():
    listbox.delete(0, tk.END)
    for t in tasks:
        status = "✓" if t["completed"] else "✗"
        deadline = f" (Due: {t['deadline']})" if t["deadline"] else ""
        listbox.insert(tk.END, f"{status} {t['task']}{deadline}")

# UI Setup
root = tk.Tk()
root.title("To-Do App")

tk.Label(root, text="Task:").pack()
entry = tk.Entry(root, width=40)
entry.pack()

tk.Label(root, text="Deadline (YYYY-MM-DD HH:MM):").pack()
deadline_entry = tk.Entry(root, width=40)
deadline_entry.pack()

tk.Button(root, text="Add Task", command=add_task).pack()
tk.Button(root, text="Mark Completed", command=mark_done).pack()
tk.Button(root, text="Delete Task", command=delete_task).pack()

listbox = tk.Listbox(root, width=60, height=15)
listbox.pack()

root.mainloop()
