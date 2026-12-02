# Testing GitHub Actions

from flask import Flask, jsonify
app = Flask(__name__)
@app.route("/")
def index():
    return jsonify(message="Versi 3: uji auto-update Watchtower!")
@app.route("/health")
def health():
    return jsonify(status="ok")