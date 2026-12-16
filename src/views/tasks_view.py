
# Tasks View - UI for the Student To-Do List.

import customtkinter as ctk
from controllers.task_controller import TaskController

class TasksView(ctk.CTkFrame):
    def __init__(self, master,user, on_back):
        super().__init__(master)
        self.on_back = on_back
        self.task_controller = TaskController(user.username)
        self._build_ui()
        self.refresh_tasks_list()

    def _build_ui(self):
        ctk.CTkLabel(self, text="My Tasks & To-Do List", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)

        self.add_frame = ctk.CTkFrame(self)
        self.add_frame.pack(pady=10, fill="x", padx=20)

        self.title_entry = ctk.CTkEntry(self.add_frame, placeholder_text="Task Title", width=250)
        self.title_entry.pack(side="left", padx=10, pady=10)

        self.date_entry = ctk.CTkEntry(self.add_frame, placeholder_text="Due Date (YYYY-MM-DD)", width=150)
        self.date_entry.pack(side="left", padx=10, pady=10)

        ctk.CTkButton(self.add_frame, text="Add Task", command=self._add_task).pack(side="left", padx=10)

        self.error_label = ctk.CTkLabel(self, text="", text_color="red")
        self.error_label.pack(pady=5)

        self.scroll_frame = ctk.CTkScrollableFrame(self, width=700, height=400)
        self.scroll_frame.pack(pady=20, fill="both", expand=True)

        ctk.CTkButton(self, text="Back to Dashboard", command=self.on_back, width=150).pack(pady=10)

    def refresh_tasks_list(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
            
        tasks = self.task_controller.get_all_tasks()
        if not tasks:
            ctk.CTkLabel(self.scroll_frame, text="No tasks yet. Add one above!").pack(pady=20)
            return

        for task in tasks:
            self._create_task_row(task)

    def _create_task_row(self, task):
        row = ctk.CTkFrame(self.scroll_frame)
        row.pack(fill="x", pady=5, padx=5)

        text_color = "red" if task.is_overdue() and not task.is_completed else "white"
        status_text = "✅" if task.is_completed else "⏳"
        
        ctk.CTkLabel(row, text=f"{status_text} {task.title} (Due: {task.due_date})", 
                     font=ctk.CTkFont(size=14), text_color=text_color).pack(side="left", padx=10, pady=10)
        
        ctk.CTkButton(row, text="Toggle", width=80, command=lambda t=task: self.toggle_task(t)).pack(side="right", padx=5)
        ctk.CTkButton(row, text="Delete", fg_color="red", width=80, command=lambda t=task: self.delete_task(t)).pack(side="right", padx=5)

    def _add_task(self):
        title = self.title_entry.get()
        date = self.date_entry.get()
        self.error_label.configure(text="")
        import re
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", date):
            self.error_label.configure(text="Invalid date format. Please use YYYY-MM-DD.")
            return

        try:
            self.task_controller.create_task(title, date)
            self.title_entry.delete(0, "end")
            self.date_entry.delete(0, "end")
            self.refresh_tasks_list()
        except ValueError as e:
            self.error_label.configure(text=str(e))

    def toggle_task(self, task):
        self.task_controller.toggle_task(task.id)
        self.refresh_tasks_list()

    def delete_task(self, task):
        self.task_controller.delete_task(task.id)
        self.refresh_tasks_list()