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
from views.student_dashboard import StudentDashboard
from views.deck_editor import DeckEditor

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
        self.current_deck = None
        self.show_login_screen()

    def show_login_screen(self):
        # Clears the window and shows the Login View.
        for widget in self.winfo_children():
            widget.destroy()
        
        # Pass the handle_dashboard method as a callback
        self.login_frame = LoginView(self, on_login_success=self.handle_login_success)
        # relx=0.5 and rely=0.5 means "50% across, 50% down"
        # anchor="center" means "use the center of the frame as the pivot point"
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")

    def handle_login_success(self, user):
        # Called by the LoginView when authentication is successful.
        self.current_user = user
        if user.role == "Admin":
            self.show_admin_placeholder() 
        else:
            self.show_student_dashboard()

    def show_student_dashboard(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.dashboard_frame = StudentDashboard(self, self.current_user, on_logout=self.show_login_screen)

    def show_deck_editor(self, deck):
        self.current_deck = deck
        for widget in self.winfo_children():
            widget.destroy()
        self.editor_frame = DeckEditor(self, deck, on_back=self.show_student_dashboard)

    def show_admin_placeholder(self):
        for widget in self.winfo_children():
            widget.destroy()
        ctk.CTkLabel(self, text="Admin Dashboard (Coming Day 5)", font=ctk.CTkFont(size=28)).pack(pady=40)
        ctk.CTkButton(self, text="Logout", command=self.show_login_screen).pack(pady=20)

if __name__ == "__main__":
    setup_app_theme()
    app = AthensApp()
    app.mainloop()
