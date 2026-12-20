from flask import Flask, render_template, request, jsonify
from chatbot import FAQChatbot
from database import init_db, save_message, get_recent_messages

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-for-production"

bot = FAQChatbot("intents.json")
init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()

    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    if len(message) > 500:
        return jsonify({"error": "Please keep your message under 500 characters."}), 400

    result = bot.get_response(message)
    save_message(message, result["response"], result["intent"], result["confidence"])
    return jsonify(result)

@app.route("/history", methods=["GET"])
def history():
    return jsonify({"messages": get_recent_messages(limit=30)})

if __name__ == "__main__":
    app.run(debug=True)
