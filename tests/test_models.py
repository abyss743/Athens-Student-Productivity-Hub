
# Quick test script to verify the Models work correctly before building the UI.

import sys
import os
# This allows us to use 'from models.card import Card' just like main.py does.
src_path = os.path.abspath(os.path.join(os.path.dirname(__file__), 'src'))
sys.path.insert(0, src_path)

from src.models.card import Card
from src.models.deck import Deck
from src.models.task import Task

def run_tests():
    print("--- Testing Card ---")
    card1 = Card(front="What is Python?", back="A programming language.")
    print(f"Card ID: {card1.id}")
    print(f"Card Front: {card1.front}")
    
    print("\n--- Testing Deck ---")
    deck1 = Deck(name="Python Basics")
    deck1.add_card(card1)
    print(f"Deck Name: {deck1.name}")
    print(f"Cards in Deck: {len(deck1.get_cards())}")
    
    print("\n--- Testing Task ---")
    task1 = Task(title="Finish Portfolio", due_date="2027-01-15")
    print(f"Task: {task1.title}")
    print(f"Is Overdue? {task1.is_overdue()}")
    task1.toggle_complete()
    print(f"Is Completed? {task1.is_completed}")

    print("\n--- Testing Serialization (to_dict) ---")
    print(deck1.to_dict())

if __name__ == "__main__":
    run_tests()