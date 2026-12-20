import json, os

DATA_FILE = os.path.join("data", "data.json")

def load_data():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get("users", []), data.get("projects", []), data.get("tasks", [])
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return [], [], []

def save_data(users, projects, tasks):
    os.makedirs(os.path.dirname(DATA_FILE) or ".", exist_ok=True)
    data = {
        "users": [u.to_dict() for u in users],
        "projects": [p.to_dict() for p in projects],
        "tasks": [t.to_dict() for t in tasks],
    }
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)