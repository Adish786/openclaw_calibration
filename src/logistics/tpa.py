def calculate_tpa(days: int) -> float:
    """TPA is approx R$ 92 per day for foreigners (2025)."""
    daily_rate = 92.0
    return days * daily_rate