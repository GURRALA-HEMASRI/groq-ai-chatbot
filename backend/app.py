# backend/app.py

from flask import Flask
from flask_cors import CORS
from routes.chat_routes import chat_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(chat_bp)

@app.route("/")
def home():
    return {"message": "Groq Backend Running 🚀"}

if __name__ == "__main__":
    app.run(debug=True, port=5000)