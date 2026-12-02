

from flask import Flask, Response, jsonify, request
from constants import ERR_INVALID_PAYLOAD
from services import create_student

app = Flask(__name__)


@app.route("/students", methods=["POST"])
def add_student() -> tuple[Response, int]:
    """Handle POST requests to create a new student record."""
    payload = request.get_json(silent=True)
    if not payload or "name" not in payload or "mark" not in payload:
        return jsonify({"error": ERR_INVALID_PAYLOAD}), 400

    try:
        student = create_student(payload["name"], payload["mark"])
        return jsonify(student), 201
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400