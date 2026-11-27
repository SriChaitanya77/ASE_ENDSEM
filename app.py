from flask import Flask, jsonify, request

app = Flask(__name__)

# Demo data (stored in memory; resets when the app restarts)
assignments = [
    {"id": 1, "title": "Complete CI/CD lab", "completed": False},
    {"id": 2, "title": "Submit Python assignment", "completed": False},
]

@app.get("/")
def home():
    return """
    <h1>Student Assignment Tracker</h1>
    <p>API is running.</p>
    <p>Try <a href='/assignments'>/assignments</a> to view assignments.</p>
    """

@app.get("/assignments")
def get_assignments():
    return jsonify(assignments)

@app.post("/assignments/<int:assignment_id>/complete")
def mark_complete(assignment_id):
    assignment = next((a for a in assignments if a["id"] == assignment_id), None)
    if assignment is None:
        return jsonify({"error": "Assignment not found"}), 404
    assignment["completed"] = True
    return jsonify(assignment), 200

@app.post("/assignments")
def add_assignment():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400
    new_id = max((a["id"] for a in assignments), default=0) + 1
    assignment = {"id": new_id, "title": title, "completed": False}
    assignments.append(assignment)
    return jsonify(assignment), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
