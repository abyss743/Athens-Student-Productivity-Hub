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
from views.admin_dashboard import AdminDashboard
from views.deck_editor import DeckEditor
from views.quiz_view import QuizView
from views.tasks_view import TasksView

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
            self.show_admin_dashboard() 
        else:
            self.show_student_dashboard()

    def show_student_dashboard(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.dashboard_frame = StudentDashboard(self, self.current_user, on_logout=self.show_login_screen)
        # Packs the frame to fill the window
        self.dashboard_frame.pack(fill="both", expand=True)
    def start_quiz(self, deck):
        # Starts the quiz for a specific deck.
        for widget in self.winfo_children():
            widget.destroy()
        self.quiz_frame = QuizView(self, deck,self.current_user, on_finish=self.show_student_dashboard)
        self.quiz_frame.pack(fill="both", expand=True)

    def show_deck_editor(self, deck):
        self.current_deck = deck
        for widget in self.winfo_children():
            widget.destroy()
        self.editor_frame = DeckEditor(self, deck,self.current_user, on_back=self.show_student_dashboard)
        self.editor_frame.pack(fill="both", expand=True)

    def show_admin_dashboard(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.admin_frame = AdminDashboard(self, self.current_user, on_logout=self.show_login_screen)
        self.admin_frame.pack(fill="both", expand=True)

    def show_tasks_view(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.tasks_frame = TasksView(self,self.current_user, on_back=self.show_student_dashboard)
        self.tasks_frame.pack(fill="both", expand=True)

if __name__ == "__main__":
    setup_app_theme()
    app = AthensApp()
    app.mainloop()
