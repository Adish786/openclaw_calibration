def translate_pt_to_en(text: str, preserve_terms: list = None) -> str:
    """Mock translation from Portuguese to English."""
    # Simple mock mapping for demonstration
    mock_map = {
        "Pesquisador estrangeiro deve registrar-se no SISBIO.": "Foreign researcher must register in SISBIO.",
        "Coleta de espécimes requer autorização específica.": "Specimen collection requires specific authorization.",
        "UNESCO World Heritage site: Fernando de Noronha. No removal of natural materials.": "UNESCO World Heritage site: Fernando de Noronha. No removal of natural materials."
    }
    translated = mock_map.get(text, f"[MOCK TRANSLATION] {text}")
    if preserve_terms:
        for term in preserve_terms:
            if term in text:
                translated = translated.replace(term, f"[{term}]")
    return translated