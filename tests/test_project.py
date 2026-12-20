from models.project import Project
from models.task import Task


def test_project_stores_fields_and_attaches_task():
    project = Project("Launch", "Ship product", "2026-12-31", user_id=3, id=10)
    task = Task("Test release", "Run final tests")

    project.add_task(task)

    assert project.to_dict() == {
        "id": 10,
        "name": "Launch",
        "description": "Ship product",
        "due_date": "2026-12-31",
        "user_id": 3,
    }
    assert project.tasks == [task]


def test_project_round_trip():
    project = Project.from_dict({
        "id": 11,
        "name": "Migration",
        "description": "Move services",
        "due_date": "2027-01-15",
        "user_id": 4,
    })

    assert project.to_dict()["name"] == "Migration"
    assert project.to_dict()["id"] == 11
