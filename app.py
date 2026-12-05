"""Flask backend for the User Profile Card Generator application."""

from urllib.parse import urlparse
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

MAX_NAME_LENGTH = 100
MAX_BIO_LENGTH = 500
MAX_URL_LENGTH = 2048


def validate_and_sanitize_url(raw_url: str) -> tuple[bool, str]:
    """Validate and sanitize an image URL.

    Ensures the URL uses http or https, includes a valid network location,
    contains no whitespace/control characters, and does not exceed MAX_URL_LENGTH.
    """
    cleaned = raw_url.strip()
    if not cleaned:
        return False, "Profile Image URL is required."

    if len(cleaned) > MAX_URL_LENGTH:
        return False, f"Profile Image URL must be {MAX_URL_LENGTH} characters or fewer."

    if any(ch.isspace() or ord(ch) < 32 for ch in cleaned):
        return False, "Profile Image URL must not contain spaces or control characters."

    parsed = urlparse(cleaned)
    if parsed.scheme.lower() not in ("http", "https"):
        return False, "Profile Image URL must start with http:// or https://."

    if not parsed.netloc or "." not in parsed.netloc and "localhost" not in parsed.netloc.lower():
        return False, "Profile Image URL must include a valid domain name."

    # Reject credentials embedded in URL (e.g., https://user:pass@host)
    if parsed.username or parsed.password:
        return False, "Profile Image URL must not contain embedded credentials."

    return True, cleaned


@app.get("/")
def index():
    """Render the main profile card generator page."""
    return render_template("index.html")


@app.post("/generate_profile")
def generate_profile():
    """Validate submitted profile fields and return formatted JSON."""
    if not request.is_json:
        return jsonify({
            "success": False,
            "error": "Request content type must be application/json.",
        }), 415

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({
            "success": False,
            "error": "Invalid JSON payload.",
        }), 400

    raw_name = payload.get("name")
    raw_bio = payload.get("bio")
    raw_image_url = payload.get("image_url")

    if not isinstance(raw_name, str) or not raw_name.strip():
        return jsonify({
            "success": False,
            "error": "Full Name is required.",
            "field": "name",
        }), 400

    if not isinstance(raw_bio, str) or not raw_bio.strip():
        return jsonify({
            "success": False,
            "error": "Short Bio is required.",
            "field": "bio",
        }), 400

    if not isinstance(raw_image_url, str):
        return jsonify({
            "success": False,
            "error": "Profile Image URL is required.",
            "field": "image_url",
        }), 400

    name = " ".join(raw_name.strip().split())
    bio = raw_bio.strip()

    if len(name) > MAX_NAME_LENGTH:
        return jsonify({
            "success": False,
            "error": f"Full Name must be {MAX_NAME_LENGTH} characters or fewer.",
            "field": "name",
        }), 400

    if len(bio) > MAX_BIO_LENGTH:
        return jsonify({
            "success": False,
            "error": f"Short Bio must be {MAX_BIO_LENGTH} characters or fewer.",
            "field": "bio",
        }), 400

    is_valid_url, url_result = validate_and_sanitize_url(raw_image_url)
    if not is_valid_url:
        return jsonify({
            "success": False,
            "error": url_result,
            "field": "image_url",
        }), 400

    return jsonify({
        "success": True,
        "profile": {
            "name": name,
            "bio": bio,
            "image_url": url_result,
        },
    }), 200


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
