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
# Adds the 'src' directory to the system path.
# This ensures that imports like 'from views.main_menu import MainMenu' 
# work regardless of where the script is executed from.
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
def setup_app_theme():
    """
    Configures the global appearance and color theme.
    Centralizing this ensures a consistent look and feel across all views.
    """
    # Set to "Dark" mode for a modern, distraction-free study environment
    ctk.set_appearance_mode("Dark")  
    # Set the accent color theme
    ctk.set_default_color_theme("blue")  
def main():
    """Main execution function. Sets up the root window and starts the event loop."""
    setup_app_theme()
    
    # Initialize the main application window (The Root View)
    app = ctk.CTk()
    app.title("Athens - Student Productivity Hub")
    
    # Set initial size and minimum size to ensure UI elements don't overlap on resize
    app.geometry("1000x700")
    app.minsize(800, 600)
    
 
    welcome_label = ctk.CTkLabel(
        app, 
        text="Welcome to Athens\nSystem Initialized Successfully.", 
        font=ctk.CTkFont(size=28, weight="bold")
    )
    welcome_label.pack(padx=20, pady=20, expand=True)
    
    # Start the UI event loop (keeps the window open and listening for clicks/keys)
    app.mainloop()
if __name__ == "__main__":
    main()
