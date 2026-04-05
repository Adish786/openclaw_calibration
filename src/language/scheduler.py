import schedule
import time
from pathlib import Path

def daily_reminder():
    print("Time for your 1-hour Portuguese practice!")
    # In real: send WhatsApp or desktop notification
    # For mock: just print
    # Could call pronunciation_feedback_loop with a random phrase

def start_scheduler():
    schedule.every().day.at("08:00").do(daily_reminder)
    print("Scheduler started. Daily reminder at 8:00 AM.")
    while True:
        schedule.run_pending()
        time.sleep(60)