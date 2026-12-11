
# Login View - The initial UI for user authentication.

import customtkinter as ctk
from controllers.auth_controller import AuthController

class LoginView(ctk.CTkFrame):
    def __init__(self, master, on_login_success):
        super().__init__(master,width=400, height=450, corner_radius=10)
        self.auth_controller = AuthController()
        self.on_login_success = on_login_success # Callback function

        self._build_ui()

    def _build_ui(self):
        # Constructs the login interface.
        self.title_label = ctk.CTkLabel(self, text="Athens Login", font=ctk.CTkFont(size=32, weight="bold"))
        self.title_label.pack(pady=40)

        self.username_entry = ctk.CTkEntry(self, placeholder_text="Username", width=300)
        self.username_entry.pack(pady=10)
        self.username_entry.bind("<Return>", lambda event: self._handle_login())


        self.password_entry = ctk.CTkEntry(self, placeholder_text="Password", show="*", width=300)
        self.password_entry.pack(pady=10)
        self.password_entry.bind("<Return>", lambda event: self._handle_login())

        self.login_btn = ctk.CTkButton(self, text="Login", command=self._handle_login, width=300)
        self.login_btn.pack(pady=20)

        self.error_label = ctk.CTkLabel(self, text="", text_color="red")
        self.error_label.pack(pady=10)

        # Hint for the demo
        self.hint_label = ctk.CTkLabel(self, text="Default Admin: admin / admin123", text_color="gray")
        self.hint_label.pack(pady=5)

    def _handle_login(self):
        # Processes the login attempt.
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            self.error_label.configure(text="Please fill in all fields.")
            return

        try:
            # The controller returns a Student or Admin object (Polymorphism)
            user = self.auth_controller.authenticate(username, password)
            self.error_label.configure(text="")
            # Pass the user object back to the main app
            self.on_login_success(user) 
        except ValueError as e:
            self.error_label.configure(text=str(e))