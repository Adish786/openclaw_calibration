from pathlib import Path
from jinja2 import Template
from config.settings import PROCESSED_DIR

def find_pousadas_near_sueste():
    """Mock: return list of pousadas with WhatsApp numbers."""
    return [
        {"name": "Pousada do Sueste", "whatsapp": "+5581999999999", "visitor_access": True, "private_room": True},
        {"name": "Pousada Maravilha", "whatsapp": "+558188888888", "visitor_access": True, "private_room": False},
    ]

def draft_whatsapp_message(pousada_name: str, check_in: str, check_out: str):
    template_str = """
Olá, gostaria de saber disponibilidade para uma reserva de {{ duration }} dias a partir de {{ check_in }}.  
Preciso de um quarto privado com entrada para visitantes (acesso à Enseada do Sueste).  
Sou pesquisador da Universidade de Bristol. Obrigado.
"""
    template = Template(template_str)
    msg = template.render(duration=30, check_in=check_in)
    return msg