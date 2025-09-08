import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import requests
import os
from pathlib import Path

def save_task():
    task_title = entry_title.get().strip()
    task_desc = entry_desc.get().strip()

    if not task_title or not task_desc:
        messagebox.showerror("Error", "Task title and description are required.")
        return

    try:
        tasks_file = Path.home() / "tasks.txt"
        tasks_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(tasks_file, 'a', encoding='utf-8') as file:
            file.write(f"Title: {task_title}\nDescription: {task_desc}\n\n")
        
        messagebox.showinfo("Success", f"Task saved to:\n{tasks_file}")
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save task:\n{str(e)}")

def upload_file():
    file_path = filedialog.askopenfilename()
    task_title = entry_title.get().strip()
    task_desc = entry_desc.get().strip()

    if not all([task_title, task_desc, file_path]):
        messagebox.showerror("Error", "Task title, description, and file are required.")
        return

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            data = {'title': task_title, 'desc': task_desc}
            response = requests.post(
                "http://localhost:8080/upload",
                data=data,
                files=files,
                timeout=10
            )
            
        if response.status_code == 200:
            messagebox.showinfo("Success", "File uploaded successfully!")
        else:
            messagebox.showerror("Error", f"Upload failed. Status code: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error", f"Upload failed:\n{str(e)}")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

def view_tasks():
    tasks_file = Path.home() / "tasks.txt"
    
    if not tasks_file.exists():
        messagebox.showinfo("No Tasks", "No tasks have been saved yet.")
        return
    
    try:
        with open(tasks_file, 'r', encoding='utf-8') as file:
            tasks_content = file.read()
        
        # Create a new window for viewing tasks
        view_window = tk.Toplevel(root)
        view_window.title("Saved Tasks")
        view_window.geometry("600x400")
        
        # Add scrollable text widget
        text_area = scrolledtext.ScrolledText(
            view_window,
            wrap=tk.WORD,
            width=70,
            height=25,
            font=("Arial", 10)
        )
        text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Insert tasks and make read-only
        text_area.insert(tk.INSERT, tasks_content)
        text_area.configure(state='disabled')
        
        # Add close button
        close_btn = tk.Button(
            view_window,
            text="Close",
            command=view_window.destroy
        )
        close_btn.pack(pady=5)
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to read tasks:\n{str(e)}")

# UI setup
root = tk.Tk()
root.title("Task Uploader")

frame = tk.Frame(root, padx=20, pady=20)
frame.pack()

# Input fields
tk.Label(frame, text="Task Title").grid(row=0, column=0, sticky="w")
entry_title = tk.Entry(frame, width=50)
entry_title.grid(row=1, column=0, pady=(0,10))

tk.Label(frame, text="Task Description").grid(row=2, column=0, sticky="w")
entry_desc = tk.Entry(frame, width=50)
entry_desc.grid(row=3, column=0, pady=(0,20))

# Button frame
button_frame = tk.Frame(frame)
button_frame.grid(row=4, column=0, pady=10)

tk.Button(button_frame, text="Save Task Locally", command=save_task).pack(side="left", padx=5)
tk.Button(button_frame, text="Upload Task", command=upload_file).pack(side="left", padx=5)
tk.Button(button_frame, text="View Tasks", command=view_tasks).pack(side="left", padx=5)

root.mainloop()