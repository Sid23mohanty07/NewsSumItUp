from flask import Flask, request, jsonify, send_file
from flask_cors import CORS

from services.scraper import extract_article
from services.summarizer import generate_summary
from services.sentiment import analyze_sentiment
from services.fakemeter import fake_score
from services.keywords import extract_keywords
from services.tts_service import make_audio

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return {"status": "Backend API Running 🚀"}


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    url = data.get("url")
    text_input = data.get("text")

    if not url and not text_input:
        return jsonify({"error": "Provide either URL or text"}), 400

    article_text = text_input if text_input else extract_article(url)

    if not article_text:
        return jsonify({"error": "Unable to extract article"}), 400

    summary = generate_summary(article_text)
    sentiment = analyze_sentiment(article_text)
    fake_prob, bias = fake_score(article_text)
    keywords = extract_keywords(article_text)

    return jsonify({
        "summary": summary,
        "sentiment": sentiment,
        "fake_probability": fake_prob,
        "bias": bias,
        "keywords": keywords,
        "language": "en"
    })


@app.route("/tts", methods=["POST"])
def tts():
    data = request.json
    text = data.get("text")
    lang = data.get("lang", "en")

    if not text:
        return jsonify({"error": "Text required"}), 400

    file_path = make_audio(text, lang)
    return send_file(file_path, mimetype="audio/mp3")


if __name__ == "__main__":
    app.run(debug=True)
