from models.person import Person
class User(Person):
    _id_counter = 1

    def __init__(self, username: str, email: str, id: int = None):
        super().__init__(name=username, email=email)
        self._username = username
        self._id = id if id is not None else User._id_counter
        User._id_counter += 1
        self.project =[]

    def add_project(self, project):
        self.project.append(project)
    @classmethod
    def from_dict(cls, data: dict):
        return cls(username=data['username'], email=data['email'], id=data.get('id'))
    
    def to_dict(self):
        return {'id': self._id,'username': self._username,'email': self.email}
    
    def __repr__(self) -> str:
        return f"User(id={self._id!r}, username={self._username!r}, email={self.email!r})"