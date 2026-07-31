# Simple Calculator

A simple calculator project built with a Flask backend and a minimal HTML/CSS/JavaScript frontend.

## Project files

- `app.py` — Flask application that exposes a `/calculate` endpoint.
- `calculator.py` — core calculator logic for add, subtract, multiply, divide.
- `index.html` — frontend UI for entering numbers and selecting an operation.
- `script.js` — frontend logic that sends requests to the Flask backend.
- `style.css` — basic styling for the calculator UI.
- `package.json` — example JSON payload for the API request.

## Setup

1. Install Python dependencies:

```bash
pip install flask flask-cors
```

2. Start the backend server:

```bash
python app.py
```

3. Open `index.html` in your browser.

## Usage

1. Enter a first number and second number.
2. Select an operation: add, subtract, multiply, or divide.
3. Click `Calculate`.
4. The result appears on the page.

## Notes

- The frontend sends a POST request to `http://127.0.0.1:5000/calculate`.
- Division by zero is handled by the backend.
- `package.json` is included as a sample request payload, not a full Node package manifest.
