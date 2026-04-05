from pathlib import Path
from config.settings import RAW_DIR



def fetch_ibama_rules():
    """Return mock IBAMA rules (no external requests)."""
    mock_html = """
    <html><body>
    <h1>Instrução Normativa IBAMA</h1>
    <p>Pesquisador estrangeiro deve registrar-se no SISBIO.</p>
    <p>Coleta de espécimes requer autorização específica.</p>
    </body></html>
    """
    # Save raw for reference
    (RAW_DIR / "ibama_rules.html").write_text(mock_html)
    # Extract plain text (simple, no BeautifulSoup)
    text = mock_html.replace("<html><body>", "").replace("</body></html>", "")
    text = text.replace("<h1>", "").replace("</h1>", "\n")
    text = text.replace("<p>", "").replace("</p>", "\n")
    return text.strip()

def fetch_unesco_rules():
    """Return mock UNESCO rules."""
    mock = "UNESCO World Heritage site: Fernando de Noronha. No removal of natural materials."
    (RAW_DIR / "unesco_rules.txt").write_text(mock)
    return mock