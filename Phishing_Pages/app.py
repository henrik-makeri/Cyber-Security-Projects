# Flask is doing the web app part here.
from flask import Flask, jsonify, render_template, request


# Making the app object.
app = Flask(__name__)


@app.get("/")
def home():
    # First page with a short explanation and a button.
    return render_template("index.html")


@app.get("/demo")
def demo():
    # This is the fake login page used for awareness training.
    return render_template("demo.html")


@app.post("/api/awareness-check")
def awareness_check():
    # Gets the fake form data sent by JavaScript.
    data = request.get_json(silent=True) or {}

    # Email is trimmed just so the preview looks cleaner.
    email = data.get("email", "").strip()

    # I only return a masked preview to keep it clearly demo-only.
    if email:
        email_preview = email[:3] + "***"
    else:
        email_preview = "not provided"

    response_data = {
        "message": "This was a training demo. Never enter real credentials into an untrusted page.",
        "red_flags": [
            "Unexpected login request",
            "Urgent wording designed to pressure you",
            "A page that asks for credentials without trusted context",
        ],
        "email_preview": email_preview,
    }

    return jsonify(response_data)


if __name__ == "__main__":
    # debug is off here so the app starts in a more predictable way on Windows.
    app.run(host="127.0.0.1", port=5000, debug=False)
