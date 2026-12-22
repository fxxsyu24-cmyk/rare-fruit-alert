import os
import requests
from flask import Flask
from threading import Thread

app = Flask(name)

@app.route(”/“)
def home():
    return ”Rare Fruit Alert is running!“

def send_test_message():
    webhook = os.getenv(”DISCORD_WEBHOOK_URL“)

    if not webhook:
        print(”Discord webhook is not configured.“)
        return

    try:
        response = requests.post(
            webhook,
            json={
                ”content“: ”🌌 Rare Fruit Alert เริ่มทำงานแล้ว! ระบบเชื่อมต่อ Discord สำเร็จ“
            },
            timeout=15
        )

        if response.status_code in (200, 204):
            print(”Discord test message sent successfully.“)
        else:
            print(”Discord message failed:“, response.status_code)

    except Exception as error:
        print(”Discord connection error:“, str(error))

if name == ”main“:
    Thread(target=send_test_message).start()
    port = int(os.environ.get(”PORT“, 10000))
    app.run(host=”0.0.0.0“, port=port)
