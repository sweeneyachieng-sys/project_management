import pytest

from models.person import Person


def test_person_stores_valid_name_and_email():
    person = Person("Alex", "alex@example.com")

    assert person.name == "Alex"
    assert person.email == "alex@example.com"


def test_person_rejects_empty_name():
    with pytest.raises(ValueError, match="Name cannot be empty"):
        Person("", "alex@example.com")


def test_person_rejects_invalid_email():
    with pytest.raises(ValueError, match="Invalid email address"):
        Person("Alex", "invalid-email")
