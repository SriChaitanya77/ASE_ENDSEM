import pytest
from app import app, assignments

@pytest.fixture()
def client():
    assignments.clear()
    assignments.extend([
        {"id": 1, "title": "Complete CI/CD lab", "completed": False},
        {"id": 2, "title": "Submit Python assignment", "completed": False},
    ])
    app.config["TESTING"] = True
    return app.test_client()

def test_list_assignments(client):
    response = client.get("/assignments")
    assert response.status_code == 200
    assert len(response.get_json()) == 2

def test_mark_assignment_complete(client):
    response = client.post("/assignments/1/complete")
    assert response.status_code == 200
    assert response.get_json()["completed"] is True

def test_complete_missing_assignment(client):
    response = client.post("/assignments/999/complete")
    assert response.status_code == 404

def test_add_assignment(client):
    response = client.post("/assignments", json={"title": "Study Docker"})
    assert response.status_code == 201
    assert response.get_json()["title"] == "Study Docker"
