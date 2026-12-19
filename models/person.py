class Person:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email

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