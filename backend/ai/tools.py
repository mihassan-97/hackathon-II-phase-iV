import requests

BASE_URL = "http://127.0.0.1:8000"

def get_todos():
    """Get all tasks (todos) from the API"""
    try:
        r = requests.get(f"{BASE_URL}/tasks")
        r.raise_for_status()
        return r.json()
    except Exception as e:
        # Return empty list if API call fails
        return []

def create_todo(title: str):
    """Create a new task (todo)"""
    try:
        r = requests.post(f"{BASE_URL}/tasks", json={"title": title, "description": ""})
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return {"error": str(e)}

def delete_todo(todo_id: int):
    """Delete a task (todo) by ID"""
    try:
        r = requests.delete(f"{BASE_URL}/tasks/{todo_id}")
        r.raise_for_status()
        return {"status": "deleted"}
    except Exception as e:
        return {"error": str(e)}
