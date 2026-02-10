from flask import Flask, render_template, request, jsonify
from google import genai

# ✅ NEW SDK
client = genai.Client(api_key="your_api_key_here")

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat_api():
    user_msg = request.json["message"]

    response = client.models.generate_content(
       model="gemini-2.0-flash",
        contents=user_msg,
    )

    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(debug=True)
