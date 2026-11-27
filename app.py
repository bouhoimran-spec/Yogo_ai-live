import asyncio
from flask import Flask, request, jsonify, send_file
from brain import process_query

app = Flask(__name__)

@app.route("/ask", methods=["POST"])
def ask():
    q = request.form.get("q", "")
    depth = request.form.get("depth", "fast")
    img = request.files.get("image")
    img_bytes = img.read() if img else None
    reply = asyncio.run(process_query(q, img_bytes, depth))
    return jsonify({"reply": reply})

@app.route("/")
def home(): return send_file("index.html")

@app.route("/style.css")
def css(): return send_file("style.css")

@app.route("/script.js")
def js(): return send_file("script.js")

@app.route("/intro.mp4")
def vid(): return send_file("intro.mp4")
  
