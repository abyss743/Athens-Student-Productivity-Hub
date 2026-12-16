
# Auth Controller - Handles login logic, file I/O, and exception handling.

import json
import os
from models.user import User, Student, Admin

class AuthController:
    def __init__(self):
        self.users_file = "data/users.json"
        self._ensure_users_file_exists()

    def _ensure_users_file_exists(self) -> None:
        # 1. Force create the 'data' directory if it doesn't exist
        os.makedirs("data", exist_ok=True)
        # Creates the users file with a default Admin if it doesn't exist.
        if not os.path.exists(self.users_file):
            default_admin = {
                "username": "admin",
                # Default password is 'admin123', hashed
                "password_hash": User.hash_password("admin123"), 
                "role": "Admin"
            }
            try:
                with open(self.users_file, 'w') as file:
                    json.dump([default_admin], file, indent=4)
            except IOError as e:
                print(f"Critical Error: Could not create users file. {e}")

    def load_users(self) -> list:
        # Reads users from JSON with robust exception handling.
        try:
            with open(self.users_file, 'r') as file:
                data = json.load(file)
                return data
        except FileNotFoundError:
            print("Error: Users file not found.")
            return []
        except json.JSONDecodeError:
            print("Error: Users file is corrupted. Loading empty state.")
            return []

    def authenticate(self, username: str, password: str) -> User:
        # Validates credentials and returns the appropriate User object.
        users_data = self.load_users()
        
        for user_data in users_data:
            if user_data["username"] == username:
                # Create a temporary object to verify password
                if user_data["role"] == "Admin":
                    temp_user = Admin(user_data["username"], user_data["password_hash"])
                else:
                    temp_user = Student(user_data["username"], user_data["password_hash"])
                
                if temp_user.verify_password(password):
                    return temp_user # Return the polymorphic object!
                else:
                    raise ValueError("Incorrect password.")
                    
        raise ValueError("User not found.")
    def register_user(self, username: str, password: str) -> None:
        # Registers a new Student user.
        if not username.strip() or not password.strip():
            raise ValueError("Username and password cannot be empty.")
            
        users_data = self.load_users()
        
        # Check if user already exists
        for user in users_data:
            if user["username"] == username:
                raise ValueError("Username already exists.")
                
        # Create new student
        new_user = {
            "username": username,
            "password_hash": User.hash_password(password),
            "role": "Student"
        }
        
        users_data.append(new_user)
        
        try:
            with open(self.users_file, 'w') as file:
                json.dump(users_data, file, indent=4)
        except IOError as e:
            raise IOError(f"Could not save new user: {e}")