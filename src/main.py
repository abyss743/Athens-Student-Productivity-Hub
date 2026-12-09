"""
Athens- Main Entry Point
Author- abyss743(Ivan Tamrakar)
Date: 08 December 2026
Description: Initializes the application, configures the global UI theme, 
             and launches the main root window.
"""
import customtkinter as ctk
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from views.login_view import LoginView

def setup_app_theme():
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("blue")

class AthensApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Athens - Student Productivity Hub")
        self.geometry("1000x700")
        self.minsize(800, 600)
        
        self.current_user = None
        self.show_login_screen()

    def show_login_screen(self):
        # Clears the window and shows the Login View.
        for widget in self.winfo_children():
            widget.destroy()
        
        # Pass the handle_dashboard method as a callback
        self.login_frame = LoginView(self, on_login_success=self.handle_login_success)

    def handle_login_success(self, user):
        # Called by the LoginView when authentication is successful.
        self.current_user = user
        self.show_role_based_dashboard()

    def show_role_based_dashboard(self):
        # Demonstrates Polymorphism: The UI adapts based on the User object.
        for widget in self.winfo_children():
            widget.destroy()
            
        # Get data from the user object (Polymorphism in action!)
        dashboard_data = self.current_user.get_dashboard_data()
        
        ctk.CTkLabel(self, text=dashboard_data["welcome_msg"], font=ctk.CTkFont(size=28, weight="bold")).pack(pady=40)
        ctk.CTkLabel(self, text=f"Role: {self.current_user.role}", font=ctk.CTkFont(size=18)).pack(pady=10)
        
        ctk.CTkButton(self, text="Logout", command=self.show_login_screen, width=150).pack(pady=20)

if __name__ == "__main__":
    setup_app_theme()
    app = AthensApp()
    app.mainloop()
