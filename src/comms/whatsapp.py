from jinja2 import Template
from pathlib import Path

def draft_camila_message(include_pt_phrase: bool = True):
    template_path = Path(__file__).parent / "templates" / "whatsapp_camila.j2"
    template = Template(template_path.read_text())
    pt_phrase = "Estou muito feliz por esta colaboração." if include_pt_phrase else ""
    msg = template.render(
        pt_phrase=pt_phrase,
        history_warmth="I've been thinking about that night at the pub. Looking forward to seeing you."
    )
    return msg

def draft_pousada_message(pousada_name: str, check_in: str):
    template_path = Path(__file__).parent / "templates" / "whatsapp_pousada.j2"
    template = Template(template_path.read_text())
    return template.render(pousada_name=pousada_name, check_in=check_in)