import pytest

from models.project import Project
from models.user import User


def test_user_stores_name_email_and_project():
    user = User("Alex", "alex@example.com", id=12)
    project = Project("Launch")
    user.add_project(project)

    assert user.name == "Alex"
    assert user.email == "alex@example.com"
    assert user.project == [project]
    assert user.to_dict() == {
        "id": 12,
        "username": "Alex",
        "email": "alex@example.com",
    }


def test_user_rejects_invalid_email():
    with pytest.raises(ValueError, match="Invalid email address"):
        User("Alex", "not-an-email")


def test_user_round_trip():
    user = User.from_dict({
        "id": 15,
        "username": "Sam",
        "email": "sam@example.com",
    })

    assert user.to_dict()["username"] == "Sam"
    assert user.to_dict()["id"] == 15
