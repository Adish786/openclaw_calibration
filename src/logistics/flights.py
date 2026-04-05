def search_flights(departure_date: str, return_date: str):
    """Search flights from Bristol to Fernando de Noronha via GRU or REC."""
    # Simplified mock: return fixed routes
    routes = [
        "BRS -> LHR -> GRU -> FEN (AZUL)",
        "BRS -> LHR -> REC -> FEN (GOL)"
    ]
    # In real version: use Playwright to query airline sites
    # with sync_playwright() as p:
    #     browser = p.chromium.launch(headless=True)
    #     ...
    return routes

def get_routing_constraint():
    return "Only AZUL and GOL serve FEN from Recife or Natal."
