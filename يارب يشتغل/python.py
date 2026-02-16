from openai import OpenAI
import os
from flask import Flask, request, jsonify

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/api/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=user_message
    )

    return jsonify({
        "reply": response.output_text
    })

app.run(port=3000)

fetch("/api/chat", {
  method: "POST",
  headers: {
    "Content-Type": "application/json"
  },
  body: JSON.stringify({
    message: message
  })
})
.then(res => res.json())
.then(data => {
  addMessage(data.reply, "ai");
})
.catch(err => showError(err.message));