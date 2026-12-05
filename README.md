# User Profile Card Generator

A clean, responsive web application built with **Python**, **Flask**, **HTML5**, **CSS3**, and **JavaScript (Fetch API)** that lets users enter their profile details and dynamically generate a formatted profile card.

## Features

- **Interactive Input Form**: Collects Full Name, Short Bio, and Profile Image URL with client- and server-side validation.
- **Flask JSON API**: Validates all required fields, sanitizes and validates image URLs, and returns structured JSON responses with appropriate HTTP status codes (`200`, `400`, `415`).
- **Dynamic Card Preview**: Renders a modern, rounded profile card with a circular avatar, subtle shadows, hover effects, loading indicator, error banner, and empty state.
- **Image Fallback**: Automatically displays a default SVG avatar if the provided image URL fails to load in the browser.
- **Responsive Design**: Adapts cleanly between desktop split-pane and mobile single-column layouts.

## Technology Stack

- **Backend**: Python 3, Flask
- **Frontend**: HTML5, CSS3, Vanilla JavaScript (Fetch API)
- **Data Format**: JSON

## Project Structure

```text
user-profile-card-generator/
├── app.py
├── requirements.txt
├── README.md
├── static/
│   ├── default-avatar.svg
│   ├── script.js
│   └── style.css
├── templates/
│   └── index.html
└── tests/
    └── test_app.py
```

## Installation

1. Navigate to the project directory:
   ```bash
   cd user-profile-card-generator
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Execution Commands

Start the Flask development server:

```bash
python app.py
```

Open your browser and visit `http://127.0.0.1:5000`.

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

## API Endpoint Documentation

### `GET /`
Renders the main User Profile Card Generator web application (`templates/index.html`).

### `POST /generate_profile`
Validates the submitted JSON payload and returns formatted profile data.

- **Request Headers**: `Content-Type: application/json`
- **Request Body**:
  ```json
  {
    "name": "Kiruthickraja",
    "bio": "Full Stack Developer",
    "image_url": "https://example.com/profile.jpg"
  }
  ```

- **Success Response (`200 OK`)**:
  ```json
  {
    "success": true,
    "profile": {
      "name": "Kiruthickraja",
      "bio": "Full Stack Developer",
      "image_url": "https://example.com/profile.jpg"
    }
  }
  ```

- **Validation Error Response (`400 Bad Request`)**:
  ```json
  {
    "success": false,
    "error": "Full Name is required.",
    "field": "name"
  }
  ```

- **Unsupported Media Type (`415 Unsupported Media Type`)**:
  ```json
  {
    "success": false,
    "error": "Request content type must be application/json."
  }
  ```
