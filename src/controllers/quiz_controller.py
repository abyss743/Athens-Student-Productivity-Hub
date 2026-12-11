
# Quiz Controller - Manages quiz logic and utilizes the Set data structure.

import random

class QuizController:
    def __init__(self, deck):
        self.deck = deck
        self.cards = deck.get_cards()
        random.shuffle(self.cards) # Shuffle for randomness
        
        self.current_index = 0
        self.score = 0
        
        # SET: Used to track asked card IDs. 
        # Why a Set? Sets have O(1) lookup time and automatically prevent duplicates.
        self.asked_card_ids = set() 

    def get_next_card(self):
        # Returns the next card in the shuffled list.
        if self.current_index < len(self.cards):
            card = self.cards[self.current_index]
            self.asked_card_ids.add(card.id) # Add to Set
            self.current_index += 1
            return card
        return None

    def check_answer(self, user_answer: str, correct_answer: str) -> bool:
        # Checks if the answer is correct (case-insensitive).
        is_correct = user_answer.strip().lower() == correct_answer.strip().lower()
        if is_correct:
            self.score += 1
        return is_correct

    def is_finished(self) -> bool:
        return self.current_index >= len(self.cards)

    def get_progress(self) -> str:
        return f"Question {self.current_index} of {len(self.cards)}"