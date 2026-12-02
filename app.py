from flask import Flask, Response, jsonify, render_template, request
from constants import ERR_INVALID_PAYLOAD
from services import (
    create_student,
    delete_student,
    get_all_students,
    update_student,
)

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home() -> str:
    """Render the main browser interface."""
    return render_template("index.html")


@app.route("/students", methods=["GET"])
def list_students() -> tuple[Response, int]:
    """Return all student records as JSON."""
    return jsonify(get_all_students()), 200


@app.route("/students", methods=["POST"])
def add_student() -> tuple[Response, int]:
    """Create a new student record."""
    payload = request.get_json(silent=True)
    if not payload or "name" not in payload or "mark" not in payload:
        return jsonify({"error": ERR_INVALID_PAYLOAD}), 400

    try:
        student = create_student(payload["name"], payload["mark"])
        return jsonify(student), 201
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/students/<int:student_id>", methods=["PUT"])
def edit_student(student_id: int) -> tuple[Response, int]:
    """Update an existing student record."""
    payload = request.get_json(silent=True)
    if not payload or "name" not in payload or "mark" not in payload:
        return jsonify({"error": ERR_INVALID_PAYLOAD}), 400

    try:
        updated = update_student(student_id, payload["name"], payload["mark"])
        return jsonify(updated), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except KeyError as exc:
        return jsonify({"error": exc.args[0]}), 404


@app.route("/students/<int:student_id>", methods=["DELETE"])
def remove_student(student_id: int) -> tuple[Response, int]:
    """Delete a student record."""
    try:
        delete_student(student_id)
        return jsonify({"message": f"Student {student_id} deleted."}), 200
    except KeyError as exc:
        return jsonify({"error": exc.args[0]}), 404


if __name__ == "__main__":
    app.run(debug=True)