
# Student Dashboard View - Displays available decks for the logged-in student.

import customtkinter as ctk
from controllers.deck_controller import DeckController

class StudentDashboard(ctk.CTkFrame):
    def __init__(self, master, user, on_logout):
        super().__init__(master)
        self.user = user
        self.on_logout = on_logout
        self.deck_controller = DeckController()
        
        self._build_ui()

    def _build_ui(self):
        # Constructs the student dashboard interface.
        # Header
        dashboard_data = self.user.get_dashboard_data()
        self.header = ctk.CTkLabel(self, text=dashboard_data["welcome_msg"], font=ctk.CTkFont(size=28, weight="bold"))
        self.header.pack(pady=20)

        # Create Deck Section
        self.create_frame = ctk.CTkFrame(self)
        self.create_frame.pack(pady=10, fill="x", padx=20)
        
        self.new_deck_entry = ctk.CTkEntry(self.create_frame, placeholder_text="New Deck Name", width=200)
        self.new_deck_entry.pack(side="left", padx=10, pady=10)
        
        self.create_btn = ctk.CTkButton(self.create_frame, text="Create Deck", command=self._create_new_deck)
        self.create_btn.pack(side="left", padx=10)

        # Decks List (Scrollable)
        self.scroll_frame = ctk.CTkScrollableFrame(self, width=700, height=400)
        self.scroll_frame.pack(pady=20, fill="both", expand=True)

        self.refresh_decks_list()

        # Logout Button
        self.logout_btn = ctk.CTkButton(self, text="Logout", fg_color="red", command=self.on_logout, width=100)
        self.logout_btn.pack(pady=10)

    def refresh_decks_list(self):
        # Clears and repopulates the list of decks.
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
            
        decks = self.deck_controller.get_all_decks()
        if not decks:
            ctk.CTkLabel(self.scroll_frame, text="No decks yet. Create one above!").pack(pady=20)
            return

        for deck in decks:
            self._create_deck_row(deck)

    def _create_deck_row(self, deck):
        # Creates a UI row for a single deck.
        row = ctk.CTkFrame(self.scroll_frame)
        row.pack(fill="x", pady=5, padx=5)

        ctk.CTkLabel(row, text=f"{deck.name} ({len(deck.get_cards())} cards)", font=ctk.CTkFont(size=16)).pack(side="left", padx=20, pady=10)
        
        # QUIZ BUTTON
        ctk.CTkButton(row, text="Quiz", fg_color="green", command=lambda d=deck: self.start_quiz(d)).pack(side="right", padx=5)
        
        ctk.CTkButton(row, text="Open", command=lambda d=deck: self.open_deck(d)).pack(side="right", padx=5)
        ctk.CTkButton(row, text="Delete", fg_color="red", command=lambda d=deck: self.delete_deck(d)).pack(side="right", padx=5)

    def start_quiz(self, deck):
        """Callback to start the quiz. Handled by main.py."""
        if hasattr(self.master, 'start_quiz'):
            self.master.start_quiz(deck)

    def _create_new_deck(self):
        name = self.new_deck_entry.get().strip()
        try:
            self.deck_controller.create_deck(name)
            self.deck_controller.save_decks()
            self.new_deck_entry.delete(0, "end")
            self.refresh_decks_list()
        except ValueError as e:
            print(e) # In a real app, show a UI error label

    def open_deck(self, deck):
        # Callback to open the deck editor. Handled by main.py.
        if hasattr(self.master, 'show_deck_editor'):
            self.master.show_deck_editor(deck)

    def delete_deck(self, deck):
        self.deck_controller.delete_deck(deck.id)
        self.deck_controller.save_decks()
        self.refresh_decks_list()