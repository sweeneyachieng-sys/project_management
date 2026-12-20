import json

import utils.storage as storage
from models.project import Project
from models.task import Task
from models.user import User


def test_save_and_load_data(tmp_path, monkeypatch):
    data_file = tmp_path / "data" / "data.json"
    monkeypatch.setattr(storage, "DATA_FILE", str(data_file))

    users = [User("Alex", "alex@example.com", id=1)]
    projects = [Project("Launch", "Ship it", "2026-12-31", 1, id=2)]
    tasks = [Task("Test", "Run tests", "Alex", 2, id=3)]

    storage.save_data(users, projects, tasks)

    assert json.loads(data_file.read_text(encoding="utf-8"))["users"] == [
        {"id": 1, "username": "Alex", "email": "alex@example.com"}
    ]
    loaded_users, loaded_projects, loaded_tasks = storage.load_data()
    assert loaded_users[0]["username"] == "Alex"
    assert loaded_projects[0]["name"] == "Launch"
    assert loaded_tasks[0]["title"] == "Test"


def test_load_missing_file_returns_empty_lists(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_FILE", str(tmp_path / "missing.json"))

    assert storage.load_data() == ([], [], [])


def test_load_invalid_json_returns_empty_lists(tmp_path, monkeypatch):
    data_file = tmp_path / "data.json"
    data_file.write_text("{invalid", encoding="utf-8")
    monkeypatch.setattr(storage, "DATA_FILE", str(data_file))

    assert storage.load_data() == ([], [], [])
