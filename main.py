import os
import requests
from flask import Flask
from threading import Thread

app = Flask(__name__)


@app.route("/")
def home():
    return "Rare Fruit Alert is running!"


def send_test_message():
    webhook = os.getenv("DISCORD_WEBHOOK_URL")

    if not webhook:
        print("Discord webhook is not configured.")
        return

    try:
        response = requests.post(
            webhook,
            json={
                "content": "Rare Fruit Alert: Discord connection successful!"
            },
            timeout=15
        )

        if response.status_code in (200, 204):
            print("Discord test message sent successfully.")
        else:
            print("Discord message failed:", response.status_code)

    except Exception as error:
        print("Discord connection error:", str(error))


if __name__ == "__main__":
    Thread(target=send_test_message, daemon=True).start()

    port = int(os.environ.get("PORT", 10000))

    app.run(
        host="0.0.0.0",
        port=port
    )
