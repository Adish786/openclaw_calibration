from src.comms.email import draft_institutional_email
from src.comms.whatsapp import draft_camila_message, draft_pousada_message


def test_draft_institutional_email_renders_expected_fields():
    result = draft_institutional_email(
        "departamento@ufrpe.br",
        "2025-05-01",
        "Permit in progress",
    )

    assert result["to"] == "departamento@ufrpe.br"
    assert result["subject"] == "Research coordination - Fernando de Noronha expedition"
    assert "Arrival date: 2025-05-01" in result["body"]
    assert "Permit status: Permit in progress (handled by Brazilian team)" in result["body"]
    assert "Charles Hathaway" in result["body"]


def test_draft_camila_message_includes_portuguese_phrase_when_enabled():
    message = draft_camila_message(include_pt_phrase=True)

    assert "Hi Camila" in message
    assert "Estou muito feliz" in message
    assert "I've been thinking about that night at the pub." in message


def test_draft_camila_message_omits_portuguese_phrase_when_disabled():
    message = draft_camila_message(include_pt_phrase=False)

    assert "Hi Camila" in message
    assert "Estou muito feliz" not in message


def test_draft_pousada_message_renders_check_in_date():
    message = draft_pousada_message("Pousada do Sueste", "2025-05-01")

    assert "check-in em 2025-05-01" in message
    assert "quarto privado" in message
