"""Flask application exposing student CRUD and simulated processing endpoints."""
from flask import Flask, jsonify, render_template, request
from services import StudentService, process_jobs

app = Flask(__name__)
students = StudentService()


@app.get("/")
def home():
    """Render the student management page."""
    return render_template("index.html")


@app.route("/students", methods=["GET", "POST"])
def student_collection():
    """List students or create a student."""
    if request.method == "GET":
        return jsonify({"students": students.list_students()}), 200

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400
    try:
        student = students.create_student(data)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify(student), 201


@app.route("/students/<int:student_id>", methods=["PUT", "DELETE"])
def student_detail(student_id):
    """Update or delete a student."""
    if request.method == "PUT":
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify({"error": "Request body must be a JSON object"}), 400
        try:
            student = students.update_student(student_id, data)
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        if student is None:
            return jsonify({"error": "Student not found"}), 404
        return jsonify(student), 200

    deleted = students.delete_student(student_id)
    if not deleted:
        return jsonify({"error": "Student not found"}), 404
    return jsonify({"message": "Student deleted"}), 200


@app.get("/process")
def process():
    """Run four independent simulated jobs in the requested execution mode."""
    mode = request.args.get("mode", "sequential").lower()
    if mode not in {"sequential", "threaded", "asyncio"}:
        return jsonify({"error": "mode must be sequential, threaded, or asyncio"}), 400
    result = process_jobs(mode)
    return jsonify(result), 200


if __name__ == "__main__":
    app.run(debug=True)
