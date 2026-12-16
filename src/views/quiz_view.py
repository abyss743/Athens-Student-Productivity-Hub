
# Quiz View - UI for taking a flashcard quiz.

import customtkinter as ctk
from controllers.quiz_controller import QuizController
from controllers.deck_controller import DeckController

class QuizView(ctk.CTkFrame):
    def __init__(self, master, deck,user, on_finish):
        super().__init__(master)
        self.deck = deck
        self.on_finish = on_finish

        # Pulls a FRESH deck from the controller so cards/total are always accurate.
        self.deck_controller = DeckController(user.username)
        self.deck = self.deck_controller.get_deck_by_id(deck.id)

        # Prevent starting a quiz on an empty deck
        if len(self.deck.get_cards()) == 0:
            ctk.CTkLabel(self, text="This deck is empty! Add cards first.", 
                         font=ctk.CTkFont(size=24, weight="bold")).pack(pady=40)
            ctk.CTkButton(self, text="Go Back", command=self.on_finish).pack(pady=20)
            return # Stop the rest of the UI from loading

        self.quiz_controller = QuizController(self.deck)
        # Guard flag to prevent double-submission
        self._answered = False
        
        self._build_ui()
        self._load_next_question()

    def _build_ui(self):
        # Constructs the quiz interface.
        self.progress_label = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=16))
        self.progress_label.pack(pady=20)

        self.question_frame = ctk.CTkFrame(self)
        self.question_frame.pack(pady=20, padx=40, fill="x")

        self.question_label = ctk.CTkLabel(self.question_frame, text="", font=ctk.CTkFont(size=24, weight="bold"))
        self.question_label.pack(pady=30)

        self.answer_entry = ctk.CTkEntry(self, placeholder_text="Type your answer here...", width=400, font=ctk.CTkFont(size=16))
        self.answer_entry.pack(pady=10)
        self.answer_entry.bind("<Return>", lambda event: self._submit_answer()) # Allow pressing Enter

        self.submit_btn = ctk.CTkButton(self, text="Submit Answer", command=self._submit_answer, width=200)
        self.submit_btn.pack(pady=10)

        self.feedback_label = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=18))
        self.feedback_label.pack(pady=10)

    def _load_next_question(self):
        # Resets the guard so the new question can be answered.
        self._answered = False
        # Loads the next card or finishes the quiz.
        card = self.quiz_controller.get_next_card()
        
        if card is None:
            self._show_results()
        else:
            self.progress_label.configure(text=self.quiz_controller.get_progress())
            self.question_label.configure(text=card.front)
            self.answer_entry.delete(0, "end")
            self.answer_entry.focus()
            self.feedback_label.configure(text="")

    def _submit_answer(self):
        # If this question was already answered, ignore further Enter/clicks.
        if self._answered:
            return
        self._answered = True
        # Processes the user's answer.
        user_answer = self.answer_entry.get()
        if not user_answer.strip():
            self._answered = False
            self.feedback_label.configure(text="⚠️ Please type an answer.", text_color="orange")
            return # Don't submit empty answers

        current_card = self.quiz_controller.cards[self.quiz_controller.current_index - 1]
        is_correct = self.quiz_controller.check_answer(user_answer, current_card.back)

        if is_correct:
            self.feedback_label.configure(text="✅ Correct!", text_color="green")
        else:
            self.feedback_label.configure(text=f"❌ Incorrect! The answer was: {current_card.back}", text_color="red")

        # Wait 1.5 seconds then load next question
        self.after(1500, self._load_next_question)

    def _show_results(self):
        # Displays the final score.
        for widget in self.winfo_children():
            widget.destroy()
            
        ctk.CTkLabel(self, text="Quiz Complete!", font=ctk.CTkFont(size=32, weight="bold")).pack(pady=40)
        
        score = self.quiz_controller.score
        total = len(self.quiz_controller.cards)
        percentage = (score / total) * 100 if total > 0 else 0
        
        ctk.CTkLabel(self, text=f"You scored {score} out of {total} ({percentage:.1f}%)", font=ctk.CTkFont(size=24)).pack(pady=20)
        
        ctk.CTkButton(self, text="Back to Dashboard", command=self.on_finish, width=200).pack(pady=20)