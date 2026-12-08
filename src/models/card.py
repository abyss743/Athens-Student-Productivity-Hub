"""
Card Model - Represents a single flashcard in Athens.
Implements encapsulation using private attributes and public properties.
"""
import uuid
from typing import Dict

class Card:
    # A single flash card which contains front(the question) and back(the answer)"
    def __init__(self,front: str, back: str, card_id: str = None):
        "initializes a new card instance"
        #generating a uniquie id if uuid is not provided
        self._id = card_id if card_id else str(uuid.uuid4())
        self._front = front
        self._back = back
    @property
    def id(self) -> str:
        """Public getter for the card ID."""
        return self._id

    @property
    def front(self) -> str:
        """Public getter for the front text."""
        return self._front

    @property
    def back(self) -> str:
        """Public getter for the back text."""
        return self._back
    # --- Public Methods ---

    def update_content(self, front: str, back: str) -> None:
        # updates content for the flash cards including validation to prevent empty cards
        if not front.strip() or not back.strip():
            raise ValueError("Card front and back cannot be empty.")
        self._front = front
        self._back = back
    def to_dict(self) -> Dict:
        #Serializes the Card object to a dictionary for JSON storage.
            return {
            "id": self._id,
            "front": self._front,
            "back": self._back
            }
    @staticmethod
    def from_dict(data: Dict) -> 'Card':
        # Static method to deserialize a dictionary back into a Card object. 
        return Card(
            front=data["front"],
            back=data["back"],
            card_id=data["id"]
        )