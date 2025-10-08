import os
import requests
from datetime import datetime

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

tasks={f"{h:02d}:{m:02d}": f"this is {h:02d}:{m:02d}" for h in range(24) for m in range(60)}


now = datetime.now().strftime("%H:%M")

pending_tasks = [msg for time, msg in tasks.items() if time >= now]
message = "\n".join(pending_tasks) if pending_tasks else f"No pending tasks. ({now})"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
payload = {"chat_id": CHAT_ID, "text": message}

requests.post(url, data=payload)
print("✅ Message sent successfully!")
