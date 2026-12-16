
# Login View - The initial UI for user authentication.

import customtkinter as ctk
from controllers.auth_controller import AuthController

class LoginView(ctk.CTkFrame):
    def __init__(self, master, on_login_success):
        super().__init__(master, width=400, height=450, corner_radius=10)
        self.auth_controller = AuthController()
        self.on_login_success = on_login_success 
        self.is_registering = False
        self._build_ui()

    def _build_ui(self):
        for widget in self.winfo_children():
            widget.destroy()

        if self.is_registering:
            self.title_label = ctk.CTkLabel(self, text="Register Student", font=ctk.CTkFont(size=32, weight="bold"))
        else:
            self.title_label = ctk.CTkLabel(self, text="Athens Login", font=ctk.CTkFont(size=32, weight="bold"))
        self.title_label.pack(pady=40)

        self.username_entry = ctk.CTkEntry(self, placeholder_text="Username", width=300)
        self.username_entry.pack(pady=10)
        self.username_entry.bind("<Return>", lambda event: self._handle_submit())

        self.password_entry = ctk.CTkEntry(self, placeholder_text="Password", show="*", width=300)
        self.password_entry.pack(pady=10)
        self.password_entry.bind("<Return>", lambda event: self._handle_submit())

        if self.is_registering:
            self.submit_btn = ctk.CTkButton(self, text="Create Account", command=self._handle_submit, width=300)
        else:
            self.submit_btn = ctk.CTkButton(self, text="Login", command=self._handle_submit, width=300)
        self.submit_btn.pack(pady=20)

        self.error_label = ctk.CTkLabel(self, text="", text_color="red")
        self.error_label.pack(pady=10)

        # Toggle Button
        if self.is_registering:
            toggle_text = "Already have an account? Login"
        else:
            toggle_text = "New student? Register here"
            
        self.toggle_btn = ctk.CTkButton(self, text=toggle_text, fg_color="transparent", 
                                        hover_color="gray", command=self._toggle_mode, width=300)
        self.toggle_btn.pack(pady=5)

        if not self.is_registering:
            self.hint_label = ctk.CTkLabel(self, text="Default Admin: admin / admin123", text_color="gray")
            self.hint_label.pack(pady=5)

    def _toggle_mode(self):
        self.is_registering = not self.is_registering
        self.error_label.configure(text="")
        self._build_ui()

    def _handle_submit(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        if not username or not password:
            self.error_label.configure(text="Please fill in all fields.")
            return

        try:
            if self.is_registering:
                self.auth_controller.register_user(username, password)
                self.error_label.configure(text="Account created! Please login.", text_color="green")
                self.is_registering = False
                self._build_ui()
            else:
                user = self.auth_controller.authenticate(username, password)
                self.on_login_success(user) 
        except ValueError as e:
            self.error_label.configure(text=str(e), text_color="red")