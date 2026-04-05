import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
MODELS_DIR = DATA_DIR / "models"
LANG_DIR = DATA_DIR / "language"

# Ensure directories exist
for d in [RAW_DIR, PROCESSED_DIR, MODELS_DIR, LANG_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# Language settings
TARGET_LANGUAGE = "pt"
NATIVE_LANGUAGE = "en"
DAILY_STUDY_HOURS = 1

# Trip dates (fixed)
TRIP_START = "2025-05-01"   # example, 2 weeks from session
TRIP_DURATION_DAYS = 30