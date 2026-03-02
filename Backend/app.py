from flask import Flask, request, jsonify
import requests
import os
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# === CONFIG ===
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.3-70b-versatile"

# === ROUTES ===
@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get("message")
    
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    # Call Groq API
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": "You are an expert AI Cyber Security Incident Responder. Help users with cybersecurity incidents, threats, and best practices."},
            {"role": "user", "content": user_message}
        ]
    }

    try:
        response = requests.post(GROQ_ENDPOINT, headers=headers, json=payload)
        response_data = response.json()
        print("Groq raw response:", response_data)  # debug

        if "choices" not in response_data:
            error_msg = response_data.get("error", {}).get("message", str(response_data))
            return jsonify({"error": f"Groq API error: {error_msg}"}), 500

        ai_message = response_data["choices"][0]["message"]["content"]

        return jsonify({"reply": ai_message, "actions": []})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# === RUN APP ===
if __name__ == "__main__":
    app.run(debug=True)
