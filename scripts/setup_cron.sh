#!/bin/bash
# Setup a cron job to run daily reminder at 8 AM
(crontab -l 2>/dev/null; echo "0 8 * * * cd $(pwd) && python src/language/scheduler.py") | crontab -
echo "Cron job installed. Daily reminder at 8 AM."