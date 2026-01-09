# app.py

def submit_feedback(name, rating, comment):
    if not name:
        return {"status": "error", "message": "Name is required"}

    if rating < 1 or rating > 5:
        return {"status": "error", "message": "Rating must be between 1 and 5"}

    return {
        "status": "success",
        "data": {
            "name": name,
            "rating": rating,
            "comment": comment
        }
    }
