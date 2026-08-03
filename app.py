from flask import Flask, jsonify


app = Flask(__name__)


@app.after_request
def add_security_headers(response):
    """Add basic browser security headers to every response."""
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    return response


@app.get("/")
def home():
    return jsonify(
        {
            "application": "Secure Flask Pipeline",
            "message": "The application is running.",
        }
    )


@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(debug=False)
