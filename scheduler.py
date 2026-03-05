"""
Daily scheduler - runs the full pipeline once per day at a configured time.
Usage:  python scheduler.py
        (keeps running in background, fires at RUN_AT_HOUR each day)

Or use cron instead:  0 7 * * * cd /path/to/drone-newsletter && python run.py
"""

import schedule
import time
import os
import logging
from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)

RUN_AT_HOUR = os.getenv("RUN_AT_HOUR", "07:00")  # 24h format, e.g. "07:00"


def run_pipeline():
    from scraper import collect_all
    from generator import generate_newsletter, save_newsletter
    from sender import send_newsletter

    log.info("Starting daily drone newsletter pipeline...")
    data = collect_all()
    html = generate_newsletter(data)
    path = save_newsletter(html)
    log.info(f"Newsletter saved to {path}")

    if os.getenv("SEND_EMAIL", "false").lower() == "true":
        send_newsletter(html)
    else:
        log.info("Email sending disabled (set SEND_EMAIL=true to enable)")


if __name__ == "__main__":
    log.info(f"Scheduler started. Newsletter will run daily at {RUN_AT_HOUR}")
    schedule.every().day.at(RUN_AT_HOUR).do(run_pipeline)

    # Run immediately on start
    run_pipeline()

    while True:
        schedule.run_pending()
        time.sleep(60)
