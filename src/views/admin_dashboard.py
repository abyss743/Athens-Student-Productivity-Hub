
# Admin Dashboard View - Displays system-wide statistics.

import customtkinter as ctk
import json
import os

class AdminDashboard(ctk.CTkFrame):
    def __init__(self, master, user, on_logout):
        super().__init__(master)
        self.user = user
        self.on_logout = on_logout
        
        self.grid(row=0, column=0, sticky="nsew")
        self._build_ui()

    def _build_ui(self):
        # Constructs the admin dashboard interface.
        # Header
        ctk.CTkLabel(self, text="System Administration", font=ctk.CTkFont(size=28, weight="bold")).pack(pady=20)
        
        # Stats Container
        stats_frame = ctk.CTkFrame(self)
        stats_frame.pack(pady=20, padx=20, fill="x")

        # Calculate stats with Exception Handling
        stats = self._calculate_system_stats()

        # Display Stats in Cards
        self._create_stat_card(stats_frame, "Total Users", stats["users"])
        self._create_stat_card(stats_frame, "Total Decks", stats["decks"])
        self._create_stat_card(stats_frame, "Total Cards", stats["cards"])

        # Logout Button
        ctk.CTkButton(self, text="Logout", fg_color="red", command=self.on_logout, width=100).pack(pady=20)

    def _create_stat_card(self, parent, title, value):
        # Helper method to create a reusable UI card for stats.
        card = ctk.CTkFrame(parent)
        card.pack(fill="x", pady=5, padx=10)
        ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=16)).pack(side="left", padx=20, pady=15)
        ctk.CTkLabel(card, text=str(value), font=ctk.CTkFont(size=20, weight="bold"), text_color="#1f6aa5").pack(side="right", padx=20, pady=15)
    def start_quiz(self, deck):
        if hasattr(self.master, 'start_quiz'):
            self.master.start_quiz(deck)

    def _calculate_system_stats(self) -> dict:
        # Reads JSON files to calculate stats. Uses Exception Handling for robustness.
        stats = {"users": 0, "decks": 0, "cards": 0}
        
        try:
            # Count Users
            if os.path.exists("data/users.json"):
                with open("data/users.json", 'r') as f:
                    stats["users"] = len(json.load(f))
                    
            # Count Decks and Cards
            if os.path.exists("data/decks.json"):
                with open("data/decks.json", 'r') as f:
                    decks = json.load(f)
                    stats["decks"] = len(decks)
                    for deck in decks:
                        stats["cards"] += len(deck.get("cards", []))
                        
        except json.JSONDecodeError:
            print("Error: A data file is corrupted. Stats may be inaccurate.")
        except Exception as e:
            print(f"Unexpected error reading stats: {e}")
            
        return stats