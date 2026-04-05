import json
from pathlib import Path
from config.settings import LANG_DIR

class Curriculum:
    def __init__(self):
        self.week1_vocab = ["bom dia", "obrigado", "por favor", "onde fica", "figo", "mangue"]
        self.week2_scenarios = ["pousada check-in", "campo com colaboradores", "mercado"]
        self.week3_field_phrases = ["Posso coletar aqui?", "Obrigado pela ajuda", "Você é muito gentil"]

    def generate_flashcards(self):
        cards = []
        for word in self.week1_vocab:
            cards.append({"pt": word, "en": self._mock_translate(word), "interval": 1})
        return cards

    def _mock_translate(self, pt):
        mapping = {"bom dia": "good morning", "obrigado": "thank you", "figo": "fig"}
        return mapping.get(pt, pt)