import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Task Manager")

        # Task list
        self.tasks = []

        # UI Elements
        self.create_widgets()

        # Start reminder checker
        self.check_reminders()

    def create_widgets(self):
        # Task input frame
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Task:").grid(row=0, column=0, padx=5, pady=5)
        self.task_entry = tk.Entry(input_frame, width=30)
        self.task_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Category:").grid(row=1, column=0, padx=5, pady=5)
        self.category_entry = tk.Entry(input_frame, width=30)
        self.category_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Reminder (HH:MM):").grid(row=2, column=0, padx=5, pady=5)
        self.reminder_entry = tk.Entry(input_frame, width=30)
        self.reminder_entry.grid(row=2, column=1, padx=5, pady=5)

        add_button = tk.Button(input_frame, text="Add Task", command=self.add_task)
        add_button.grid(row=3, column=0, columnspan=2, pady=10)
        
        # Add search text in task input frame
        tk.Label(input_frame, text="Search Task:").grid(row=3, column=0, padx=5, pady=5)
        self.search_entry = tk.Entry(input_frame, width=30)
        self.search_entry.grid(row=4, column=1, padx=5, pady=5)
        search_button = tk.Button(input_frame, text="Search", command=self.show_search_result)
        search_button.grid(row=4, column=0, pady=5)
        
        # Task list frame
        self.tree = ttk.Treeview(self.root, columns=("Task", "Category", "Reminder"), show="headings")
        self.tree.heading("Task", text="Task")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Reminder", text="Reminder")
        self.tree.pack(pady=10)

        # Mark as done button
        done_button = tk.Button(self.root, text="Mark as Done", command=self.mark_as_done)
        done_button.pack(pady=5)

    def add_task(self):
        task = self.task_entry.get()
        category = self.category_entry.get()
        reminder = self.reminder_entry.get()

        if not task or not category:
            messagebox.showwarning("Input Error", "Task and Category are required!")
            return

        try:
            reminder_time = datetime.strptime(reminder, "%H:%M") if reminder else None
        except ValueError:
            messagebox.showerror("Input Error", "Invalid time format. Use HH:MM.")
            return

        self.tasks.append({"task": task, "category": category, "reminder": reminder_time})
        self.tree.insert("", "end", values=(task, category, reminder))

        self.task_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.reminder_entry.delete(0, tk.END)

    def mark_as_done(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "No task selected!")
            return

        for item in selected_item:
            self.tree.delete(item)

    def check_reminders(self):
        now = datetime.now()
        for task in self.tasks:
            if task["reminder"] and now.time() >= task["reminder"].time():
                messagebox.showinfo("Reminder", f"Reminder for task: {task['task']}")
                task["reminder"] = None  # Disable the reminder after notifying

        # Check reminders every second
        self.root.after(1000, self.check_reminders)
        
    def find_task(self, task_name):
        search_text = self.search_entry.get().strip()
        if not search_text:
            return None
        
        # find search text like task name
        for task in self.tasks:
            if search_text.lower() in task["task"].lower():
                return task
        return None
    
    def show_search_result(self):
        task = self.find_task(self.search_entry.get())
        # show task in the tree view
        if task:
            self.tree.delete(*self.tree.get_children())
            self.tree.insert("", "end", values=(task["task"], task["category"], task["reminder"].strftime("%H:%M") if task["reminder"] else ""))
        else:
            messagebox.showinfo("Search Result", "No task found with that name.")
        

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()
