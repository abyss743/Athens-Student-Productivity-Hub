
# Task Controller - Handles CRUD operations, file I/O, and exception handling for Tasks.

import json
import os
from models.task import Task

class TaskController:
    def __init__(self,username: str):
        self.tasks_file = "data/tasks.json"
        self.tasks: list[Task] = []
        self.username = username
        self._ensure_tasks_file_exists()
        self.load_tasks()

    def _ensure_tasks_file_exists(self) -> None:
        os.makedirs("data", exist_ok=True)
        if not os.path.exists(self.tasks_file):
            try:
                with open(self.tasks_file, 'w') as file:
                    json.dump([], file, indent=4)
            except IOError as e:
                print(f"Critical Error: Could not create tasks file. {e}")

    def load_tasks(self) -> None:
        # Reads tasks from JSON with robust exception handling.
        try:
            with open(self.tasks_file, 'r') as file:
                data = json.load(file)
                self.tasks = [Task.from_dict(t) for t in data if t.get("owner") == self.username]
        except FileNotFoundError:
            self.tasks = []
        except json.JSONDecodeError:
            print("Error: Tasks file is corrupted. Starting fresh.")
            self.tasks = []

    def save_tasks(self) -> None:
        try:
            all_tasks_data = []
            if os.path.exists(self.tasks_file):
                with open(self.tasks_file, 'r') as file:
                    all_tasks_data = json.load(file)

            # Remove the current user's old tasks from the master list
            all_tasks_data = [t for t in all_tasks_data if t.get("owner") != self.username]

            # Add the current user's updated tasks
            for task in self.tasks:
                all_tasks_data.append(task.to_dict())

            # Write the combined list back to the file
            with open(self.tasks_file, 'w') as file:
                json.dump(all_tasks_data, file, indent=4)
                
        except IOError as e:
            print(f"Error saving tasks: {e}")


    def create_task(self, title: str, due_date: str) -> Task:
        if not title.strip():
            raise ValueError("Task title cannot be empty.")
        new_task = Task(title=title, due_date=due_date, owner=self.username)
        self.tasks.append(new_task)
        self.save_tasks()
        return new_task

    def get_all_tasks(self) -> list[Task]:
        return self.tasks

    def toggle_task(self, task_id: str) -> None:
        for task in self.tasks:
            if task.id == task_id:
                task.toggle_complete()
                self.save_tasks()
                return

    def delete_task(self, task_id: str) -> None:
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self.save_tasks()