class Task:
    def __init__(self, title, description, assigned_to):
        self.title = title
        self.description = description
        self.assigned_to = assigned_to

    def get_title(self):
        return self.title

    def get_description(self):
        return self.description

    def get_assigned_to(self):
        return self.assigned_to
    