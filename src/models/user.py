# User Models - Implements Abstraction, Inheritance, and Polymorphism.
from abc import ABC, abstractmethod
import hashlib
from typing import Dict, Set
# Tuple: Xonfiguration for the application
APP_CONFIG = ("Athens","1.0.0","Dark",1000,700)

class User(ABC):
    # Abstract base class for all users, enforserces strict contact
    def __init__(self, username:str,password_hash: str, role:str):
        self._username = username
        self._password_hash = password_hash
        self._role = role
    
    @property
    def username(self):
        return self._username
    
    @property
    def role(self):
        return self._role
    
    # polymorphism: Abstract method that must be implemented by child classes
    @abstractmethod
    def get_dashboard_data(self) -> Dict:
        #returns specific dashboard data based on the user's role.
        pass

    def verify_password(self, plain_password:str) -> bool:
        # hashes the input passsword and comares it to the stored hash.
        hashed_input = hashlib.sha256(plain_password.encode()).hexdigest()
        return self._password_hash == hashed_input
    
    def to_dict(self) -> Dict:
        return {
            "username": self._username,
            "password_hash": self._password_hash,
            "role": self.role
        }
    @staticmethod
    def hash_password(plain_password:str) ->str:
        # securely hashes a pssword using sha-256
        return hashlib.sha256(plain_password.encode()).hexdigest()
    
class Student(User):
    # inherits from User representing ta system admin

    def __init__(self, username: str, password_hash:str):
        super().__init__(username, password_hash,"Student")
        self._decks = [] #list of deck ids
    # POLYMORPHISM: Implementation specific to Student
    def get_dashboard_data(self) -> Dict:
        return {
            "welcome_msg": f"Welcome back, Student {self._username}!",
            "action": "Start Studying",
            "role_features": ["Flashcards", "Quizzes", "My Tasks"]
        }
    
class Admin(User):
    # Inherits from User. Represents a system administrator.
    
    def __init__(self, username: str, password_hash: str):
        super().__init__(username, password_hash, "Admin")
        # SET: Used to track unique active sessions or system stats efficiently
        self._active_sessions: Set[str] = set() 

    # POLYMORPHISM: Implementation specific to Admin
    def get_dashboard_data(self) -> Dict:
        return {
            "welcome_msg": f"System Administrator: {self._username}",
            "action": "Manage System",
            "role_features": ["View All Users", "System Stats", "Global Settings"]
        }
    
    def add_active_session(self, session_id: str) -> None:
        # Adds a session to the set. Sets automatically prevent duplicates.
        self._active_sessions.add(session_id)