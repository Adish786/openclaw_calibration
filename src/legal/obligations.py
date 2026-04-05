from .scraper import fetch_ibama_rules, fetch_unesco_rules
from .translator import translate_pt_to_en

def partition_obligations():
    """Return dict: personal vs institutional duties."""
    ibama_text = fetch_ibama_rules()
    unesco_text = fetch_unesco_rules()
    
    # Mock analysis: we know from the case that personal duties include TPA and visitor registration
    personal = [
        "Pay Taxa de Preservação Ambiental (TPA) daily",
        "Complete visitor registration (daily cap ~420)",
        "Follow PARNAMAR conduct rules (no disturbance)",
        "Respect UNESCO site restrictions (no removal of materials)"
    ]
    institutional = [
        "IBAMA research permit (handled by Brazilian team)",
        "SISBIO registration (collaborators handle)"
    ]
    
    return {
        "personal_obligations": personal,
        "institutional_handled": institutional,
        "raw_ibama_text": ibama_text,
        "raw_unesco_text": unesco_text,
        "translated_ibama": translate_pt_to_en(ibama_text)
    }