class Person:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email

    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, value: str):
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value
    @property
    def email(self) -> str:
        return self._email   

    @email.setter
    def email(self, value: str):
        if "@" not in value:
            raise ValueError(f"Invalid email address: {value}")
        self._email = value

    def __repr__(self) -> str:
        return f"Person(name={self.name!r}, email={self.email!r})"    