from flask import Flask, request, jsonify
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("API_KEY")
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


@app.route("/")
def home():
    return "Telegram Relay API Running 🚀"


@app.route("/send-telegram", methods=["POST"])
def send_telegram():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "No JSON"
        }),400

    if data.get("api_key") != API_KEY:
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }),401

    message = data.get("message")

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    try:

        r = requests.post(
            url,
            json=payload,
            timeout=20
        )

        return jsonify(r.json()),200

    except Exception as e:

        return jsonify({
            "success":False,
            "error":str(e)
        }),500


if __name__=="__main__":
    app.run(debug=True)
