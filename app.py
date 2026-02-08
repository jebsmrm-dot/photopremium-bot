from flask import Flask, request
import requests
import os

app = Flask(__name__)

TOKEN = os.getenv("BOT_TOKEN")
URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

def send_message(chat_id, text):
    requests.post(URL, json={
        "chat_id": chat_id,
        "text": text
    })

@app.route("/", methods=["POST"])
def webhook():
    data = request.json
    if not data or "message" not in data:
        return "ok"

    message = data.get("message")
    chat_id = message["chat"]["id"]
    text = message.get("text", "")

    if text.startswith("/start pack5"):
        send_message(chat_id, "Pacote 5 Fotos 💎\nValor: R$47\n\nPIX:\n91983106886\n\nEnvie o comprovante.")
    elif text.startswith("/start pack10"):
        send_message(chat_id, "Pacote 10 Fotos 💎\nValor: R$87\n\nPIX:\n91983106886\n\nEnvie o comprovante.")
    elif text.startswith("/start pack15"):
        send_message(chat_id, "Pacote 15 Fotos 💎\nValor: R$127\n\nPIX:\n91983106886\n\nEnvie o comprovante.")
    elif text.startswith("/start pack20"):
        send_message(chat_id, "👑 Pacote Premium 20 Fotos\nValor: R$167\n\nPIX:\n91983106886\n\nEnvie o comprovante.")
    elif text == "/start":
        send_message(chat_id, "Bem-vindo ao PhotoPremium! Escolha um dos pacotes no site para continuar.")

    return "ok"

if __name__ == "__main__":
    app.run()
