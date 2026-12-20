import pytest

from models.task import Task


def test_task_defaults():
    task = Task("Write tests", "Cover project logic")

    assert task.status == "Not Started"
    assert task.assigned_to == ""
    assert task.project_id is None


def test_task_status_and_completion():
    task = Task("Review", "Review implementation", "Alex", project_id=5)

    task.status = "In Progress"
    assert task.get_status() == "In Progress"

    task.complete_task()
    assert task.status == "Completed"


def test_task_rejects_invalid_status():
    task = Task("Review", "Review implementation")

    with pytest.raises(ValueError, match="Invalid status"):
        task.status = "Blocked"


def test_task_round_trip():
    task = Task.from_dict({
        "id": 21,
        "title": "Document",
        "description": "Write usage notes",
        "assigned_to": "Sam",
        "project_id": 8,
        "status": "In Progress",
    })

    assert task.to_dict()["id"] == 21
    assert task.to_dict()["status"] == "In Progress"
