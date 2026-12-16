
#Deck Model - Represents a collection of flashcards.

import uuid
from typing import List, Dict
from models.card import Card

class Deck:
    #A collection of Card objects, representing a study topic.

    def __init__(self, name: str, owner:str, deck_id: str = None):
        # Initializes a new Deck instance.
        self._id = deck_id if deck_id else str(uuid.uuid4())
        self._name = name
        self._owner = owner
        self._cards: List[Card] = []  # List to hold Card objects

    # --- Public Getters and Setters ---

    @property
    def id(self) -> str:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        # Public setter for deck name with validation.
        if not value.strip():
            raise ValueError("Deck name cannot be empty.")
        self._name = value

    # --- Public Methods ---

    def add_card(self, card: Card) -> None:
        # Adds a Card object to the deck.
        # Duck Typing: Check if the object behaves like a Card (has a to_dict method)
        # This avoids ModuleNotFoundError issues with isinstance() across different file paths.
        if not hasattr(card, 'to_dict'):
            raise TypeError("Can only add objects with a 'to_dict' method (like a Card) to a Deck.")
        self._cards.append(card)

    def remove_card(self, card_id: str) -> None:
        # Removes a card from the deck based on its ID.
        # List comprehension to filter out the card we want to delete
        self._cards = [c for c in self._cards if c.id != card_id]

    def get_cards(self) -> List[Card]:
        # Returns a copy of the list of cards to prevent external modification.
        return self._cards.copy()

    def to_dict(self) -> Dict:
        # Serializes the Deck and its Cards to a dictionary.
        return {
            "id": self._id,
            "name": self._name,
            "owner": self._owner,
            "cards": [card.to_dict() for card in self._cards]
        }

    @staticmethod
    def from_dict(data: Dict) -> 'Deck':
        # Deserializes a dictionary back into a Deck object.
        deck = Deck(name=data["name"], owner=data["owner"], deck_id=data["id"])
        for card_data in data["cards"]:
            deck.add_card(Card.from_dict(card_data))
        return deck