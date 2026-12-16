
# Deck Editor View - UI for adding and deleting flashcards within a deck.

import customtkinter as ctk
from controllers.deck_controller import DeckController

class DeckEditor(ctk.CTkFrame):
    def __init__(self, master, deck,user, on_back):
        super().__init__(master)
        self.deck = deck
        self.on_back = on_back
        self.deck_controller = DeckController(user.username)
        
        self.grid(row=0, column=0, sticky="nsew")
        self._build_ui()

    def _build_ui(self):
        # Constructs the deck editor interface.
        # Header
        self.header = ctk.CTkLabel(self, text=f"Editing: {self.deck.name}", font=ctk.CTkFont(size=24, weight="bold"))
        self.header.pack(pady=20)

        # Add Card Section
        self.add_frame = ctk.CTkFrame(self)
        self.add_frame.pack(pady=10, fill="x", padx=20)

        self.front_entry = ctk.CTkEntry(self.add_frame, placeholder_text="Front (Question)", width=250)
        self.front_entry.pack(side="left", padx=10, pady=10)

        self.back_entry = ctk.CTkEntry(self.add_frame, placeholder_text="Back (Answer)", width=250)
        self.back_entry.pack(side="left", padx=10, pady=10)

        self.add_btn = ctk.CTkButton(self.add_frame, text="Add Card", command=self._add_card)
        self.add_btn.pack(side="left", padx=10)

        # Added an error label to show validation messages to the user
        self.error_label = ctk.CTkLabel(self, text="", text_color="red")
        self.error_label.pack(pady=5)

        # Cards List (Scrollable)
        self.scroll_frame = ctk.CTkScrollableFrame(self, width=700, height=400)
        self.scroll_frame.pack(pady=20, fill="both", expand=True)

        self.refresh_cards_list()

        # Back Button
        self.back_btn = ctk.CTkButton(self, text="Back to Dashboard", command=self.on_back, width=150)
        self.back_btn.pack(pady=10)

    def refresh_cards_list(self):
        # Clears and repopulates the list of cards.
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
            
        try:
            current_deck = self.deck_controller.get_deck_by_id(self.deck.id)
            cards = current_deck.get_cards()
        except ValueError:
            cards = []

        if not cards:
            ctk.CTkLabel(self.scroll_frame, text="No cards in this deck yet.").pack(pady=20)
            return

        for card in cards:
            self._create_card_row(card)

    def _create_card_row(self, card):
        # Creates a UI row for a single flashcard.
        row = ctk.CTkFrame(self.scroll_frame)
        row.pack(fill="x", pady=5, padx=5)

        ctk.CTkLabel(row, text=f"Q: {card.front}").pack(side="left", padx=10, pady=5, anchor="w")
        ctk.CTkLabel(row, text=f"A: {card.back}").pack(side="left", padx=20, pady=5, anchor="w")
        
        ctk.CTkButton(row, text="Delete", fg_color="red", width=80, 
                      command=lambda c=card: self.delete_card(c)).pack(side="right", padx=10)

    def _add_card(self):
        front = self.front_entry.get().strip()
        back = self.back_entry.get().strip()

        self.error_label.configure(text="")
        
        try:
            self.deck_controller.add_card_to_deck(self.deck.id, front, back)
            self.deck_controller.save_decks()
            self.front_entry.delete(0, "end")
            self.back_entry.delete(0, "end")
            self.refresh_cards_list()
        except ValueError as e:
            # Show the error on the UI instead of just printing to console
            self.error_label.configure(text=str(e))

    def delete_card(self, card):
        self.deck_controller.delete_card_from_deck(self.deck.id, card.id)
        self.deck_controller.save_decks()
        self.refresh_cards_list()