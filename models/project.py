# from tkinter import NO


class Project:
    _id_counter = 1

    def __init__ (self, name, description="", due_date="",user_id=None, id=None):
        self.name = name
        self.description = description
        self.due_date = due_date
        self.user_id = user_id
        self._id = id if id is not None else Project._id_counter
        Project._id_counter += 1
        self.users = [] 
        self.tasks = []
    def add_task(self, task):
        self.tasks.append(task)    
    @classmethod
    def from_dict(cls, data: dict):
        return cls(name=data['name'], description=data.get('description', ''), due_date=data.get('due_date', ''), user_id=data.get('user_id'), id=data.get('id'))
    def to_dict(self):
        return {'id': self._id, 'name': self.name, 'description': self.description, 'due_date': self.due_date, 'user_id': self.user_id}

    def __repr__(self):
        return f"Project(id={self._id!r}, name={self.name!r}, description={self.description!r})"