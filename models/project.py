class Project:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.users = []

    def get_name(self):
        return self.name

    def get_description(self):
        return self.description