import numpy as np

def leptospirosis_risk_score(hours_in_wet_area: int, recent_rain_mm: float, vaccinated: bool) -> float:
    """Simple logistic risk model."""
    base_risk = 0.01
    risk = base_risk + 0.005 * hours_in_wet_area + 0.001 * recent_rain_mm
    if vaccinated:
        risk *= 0.1
    return min(risk, 0.5)