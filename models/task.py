class Task:
    _id_counter = 1
    VALID_STATUSES = ["Not Started", "In Progress", "Completed"]
    def __init__(self, title, description, assigned_to="",project_id=None,id=None, status="Not Started"):
        self.title = title
        self.description = description
        self.assigned_to = assigned_to
        self.project_id = project_id
        self.status = status
        self._id = id if id is not None else Task._id_counter
        Task._id_counter += 1


    def get_description(self):
        return self.description
    @property
    def status(self):
        return self._status
    @status.setter
    def status(self, value):
        if value not in Task.VALID_STATUSES:
            raise ValueError(f"Invalid status: {value}. Valid statuses are: {Task.VALID_STATUSES}")
        self._status = value

    def complete_task(self):
        self.status = "Completed"
        
    def get_assigned_to(self):
        return self.assigned_to

    def get_project_id(self):
        return self.project_id

    def get_status(self):
        return self.status

    def to_dict(self):
        return {
            'id': self._id,
            'title': self.title,
            'description': self.description,
            'assigned_to': self.assigned_to,
            'project_id': self.project_id,
            'status': self.status
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            title=data['title'],
            description=data.get('description', ''),
            assigned_to=data.get('assigned_to', ''),
            project_id=data.get('project_id'),
            id=data.get('id'),
            status=data.get('status', 'Not Started')
        )

    def to_dict(self):
        return {
            'id': self._id,
            'title': self.title,
            'description': self.description,
            'assigned_to': self.assigned_to,
            'project_id': self.project_id,
            'status': self.status
        }
    def __repr__(self):
        return f"Task(id={self._id!r}, title={self.title!r}, description={self.description!r}, assigned_to={self.assigned_to!r}, project_id={self.project_id!r}, status={self.status!r})"