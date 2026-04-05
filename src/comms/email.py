from jinja2 import Environment, FileSystemLoader
from pathlib import Path

TEMPLATE_DIR = Path(__file__).parent / "templates"

def draft_institutional_email(to: str, arrival_date: str, permit_status: str):
    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
    template = env.get_template("email_ufrpe.j2")
    body = template.render(
        arrival_date=arrival_date,
        permit_status=permit_status,
        researcher="Charles Hathaway"
    )
    return {
        "to": to,
        "subject": "Research coordination - Fernando de Noronha expedition",
        "body": body
    }