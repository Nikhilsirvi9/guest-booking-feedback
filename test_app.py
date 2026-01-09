# test_app.py

from app import submit_feedback

def test_valid_feedback():
    response = submit_feedback("John", 5, "Great stay")
    assert response["status"] == "success"

def test_invalid_rating():
    response = submit_feedback("John", 7, "Bad rating")
    assert response["status"] == "error"

def test_empty_name():
    response = submit_feedback("", 4, "Nice")
    assert response["status"] == "error"
