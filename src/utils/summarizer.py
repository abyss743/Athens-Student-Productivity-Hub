
# Note Summarizer - Generates a readable text summary from a Deck.

import os
from datetime import datetime

class NoteSummarizer:
    @staticmethod
    def generate_summary(deck) -> str:
        summary_lines = [
            f"ATHENS STUDY SUMMARY",
            f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Deck: {deck.name}",
            "=" * 40, ""
        ]
        cards = deck.get_cards()
        if not cards:
            summary_lines.append("This deck is empty.")
        else:
            for i, card in enumerate(cards, 1):
                summary_lines.append(f"Topic {i}:")
                summary_lines.append(f"Question: {card.front}")
                summary_lines.append(f"Answer:   {card.back}")
                summary_lines.append("-" * 20)
        return "\n".join(summary_lines)

    @staticmethod
    def export_to_file(deck) -> str:
        os.makedirs("summaries", exist_ok=True)
        safe_name = deck.name.replace(" ", "_").replace("/", "_")
        filename = f"summaries/{safe_name}_summary.txt"
        
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(NoteSummarizer.generate_summary(deck))
        return filename