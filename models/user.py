#A user is a person who also has an email and a list of projects

from models.person import Person


class User(Person):
    def __init__(self, name, email):
        super().__init__(name)
        self.email = email
        self.projects = []

    def add_project(self, project):
        self.projects.append(project)