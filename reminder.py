# reminder.py
import os
import requests
from datetime import datetime, timedelta

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
if not TOKEN or not CHAT_ID:
    raise SystemExit("Set TELEGRAM_TOKEN and CHAT_ID as env vars")

API_URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

# Your tasks (HH:MM in 24-hour, local time — here we assume IST)
TASKS = {f"{h:02d}:{m:02d}": f"this is {h:02d}:{m:02d}" for h in range(24) for m in range(60)}

# Convert runner time (UTC) to IST (UTC+5:30)
now_utc = datetime.utcnow()
now_ist = now_utc + timedelta(hours=5, minutes=30)
current_time = now_ist.strftime("%H:%M")

def send(text):
    resp = requests.post(API_URL, data={"chat_id": CHAT_ID, "text": text})
    print("telegram response:", resp.status_code, resp.text)

# Send only if a task is exactly due at this minute
if current_time in TASKS:
    text = f"[{current_time}] Reminder: {TASKS[current_time]}"
    send(text)
else:
    print(f"No task at {current_time} (IST).")
