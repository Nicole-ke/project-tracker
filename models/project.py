#A project has a title and a list of tasks, you can add a task to the list

class Project:
    def __init__(self, title):
        self.title = title
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)