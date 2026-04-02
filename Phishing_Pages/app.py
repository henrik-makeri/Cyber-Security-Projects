from flask import Flask, jsonify, render_template, request


app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/demo")
def demo():
    return render_template("demo.html")


@app.post("/api/awareness-check")
def awareness_check():
    payload = request.get_json(silent=True) or {}
    email = payload.get("email", "").strip()

    return jsonify(
        {
            "message": "This was a training demo. Never enter real credentials into an untrusted page.",
            "red_flags": [
                "Unexpected login request",
                "Urgent wording designed to pressure you",
                "A page that asks for credentials without trusted context",
            ],
            "email_preview": email[:3] + "***" if email else "not provided",
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
