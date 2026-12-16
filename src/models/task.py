
# Task Model - Represents a To-Do item for the student.

import uuid
from typing import Dict
from datetime import datetime

class Task:
    # A single task with a title, due date, and completion status.

    def __init__(self, title: str, due_date: str,owner: str, is_completed: bool = False, task_id: str = None):
        self._id = task_id if task_id else str(uuid.uuid4())
        self._title = title
        self._due_date = due_date
        self._owner = owner
        self._is_completed = is_completed

    @property
    def title(self) -> str:
        return self._title
    
    @property
    def id(self) -> str:
        return self._id

    @property
    def due_date(self) -> str:
        return self._due_date

    @property
    def is_completed(self) -> bool:
        return self._is_completed

    def toggle_complete(self) -> None:
        # Flips the completion status of the task.
        self._is_completed = not self._is_completed

    def is_overdue(self) -> bool:
        # Checks if the task is past its due date and not completed.
        if self._is_completed:
            return False
        
        try:
            # Assuming due_date is in 'YYYY-MM-DD' format
            due = datetime.strptime(self._due_date, "%Y-%m-%d")
            return datetime.now() > due
        except ValueError:
            return False

    def to_dict(self) -> Dict:
        # Serializes the Task to a dictionary.
        return {
            "id": self._id,
            "title": self._title,
            "owner": self._owner,
            "due_date": self._due_date,
            "is_completed": self._is_completed
        }

    @staticmethod
    def from_dict(data: Dict) -> 'Task':
        # Deserializes a dictionary back into a Task object.
        return Task(
            title=data["title"],
            due_date=data["due_date"],
            owner=data["owner"],
            is_completed=data["is_completed"],
            task_id=data["id"]
        )