# Deck Controller - Handles CRUD operations, file I/O, and exception handling for Decks.
import json
import os
from models.deck import Deck
from models.card import Card

class DeckController:
    def __init__(self,username: str):
        self.username = username
        self.decks_file = "data/decks.json"
        self.decks: list[Deck] = []
        
        # TUPLE: Immutable validation rules for card text lengths (Front, Back)
        self.VALIDATION_RULES = (100, 500) 
        
        # SET: Tracks unique IDs of decks that have been modified to optimize saving
        self.modified_deck_ids: set[str] = set()

        self._ensure_decks_file_exists()
        self.load_decks()

    def _ensure_decks_file_exists(self) -> None:
        # Creates the decks file if it doesn't exist.
        os.makedirs("data", exist_ok=True)
        if not os.path.exists(self.decks_file):
            try:
                with open(self.decks_file, 'w') as file:
                    json.dump([], file, indent=4)
            except IOError as e:
                print(f"Critical Error: Could not create decks file. {e}")
            

    def load_decks(self) -> None:
        # Reads decks from JSON with robust exception handling.
        try:
            with open(self.decks_file, 'r') as file:
                data = json.load(file)
                # FILTER THE DATA:
                self.decks = [Deck.from_dict(d) for d in data if d.get("owner") == self.username]
        except FileNotFoundError:
            print("Error: Decks file not found. Starting fresh.")
            self.decks = []
        except json.JSONDecodeError:
            print("Error: Decks file is corrupted. Starting fresh.")
            self.decks = []

    def save_decks(self) -> None:
        # Writes decks to JSON. Only saves if modifications were made (using Set).
        if not self.modified_deck_ids:
            return # No changes to save

        try:
            with open(self.decks_file, 'w') as file:
                # Convert Deck objects back to dictionaries for JSON
                json_data = [deck.to_dict() for deck in self.decks]
                json.dump(json_data, file, indent=4)
            
            # Clear the set after successful save
            self.modified_deck_ids.clear()
        except IOError as e:
            print(f"Error saving decks: {e}")

    # --- CRUD OPERATIONS ---

    def create_deck(self, name: str) -> Deck:
        # CREATE: Adds a new deck.
        if not name.strip():
            raise ValueError("Deck name cannot be empty.")
        
        new_deck = Deck(name=name, owner=self.username)
        self.decks.append(new_deck)
        self.modified_deck_ids.add(new_deck.id) # Track change using Set
        return new_deck

    def get_all_decks(self) -> list[Deck]:
        # READ: Returns all decks.
        return self.decks
    
    def get_deck_by_id(self, deck_id: str) -> Deck:
        # FIX: Returns the most up-to-date version of a deck from memory.
        for deck in self.decks:
            if deck.id == deck_id:
                return deck
        raise ValueError("Deck not found.")

    def delete_deck(self, deck_id: str) -> None:
        # DELETE: Removes a deck.
        self.decks = [d for d in self.decks if d.id != deck_id]
        self.modified_deck_ids.add("delete_operation") # Track change

    def add_card_to_deck(self, deck_id: str, front: str, back: str) -> None:
        # CREATE: Adds a card to a specific deck.
        # Validate using the Tuple rules
        if not front.strip() or not back.strip():
            raise ValueError("Question and Answer cannot be blank.")
        
        if len(front) > self.VALIDATION_RULES[0]:
            raise ValueError(f"Front text cannot exceed {self.VALIDATION_RULES[0]} characters.")
        if len(back) > self.VALIDATION_RULES[1]:
            raise ValueError(f"Back text cannot exceed {self.VALIDATION_RULES[1]} characters.")

        for deck in self.decks:
            if deck.id == deck_id:
                card = Card(front=front, back=back)
                deck.add_card(card)
                self.modified_deck_ids.add(deck_id) # Track change using Set
                return
        raise ValueError("Deck not found.")

    def delete_card_from_deck(self, deck_id: str, card_id: str) -> None:
        # DELETE: Removes a card from a specific deck.
        for deck in self.decks:
            if deck.id == deck_id:
                deck.remove_card(card_id)
                self.modified_deck_ids.add(deck_id)
                return