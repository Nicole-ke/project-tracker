#Here I am supposed to put a task has a title and it starts as not done. When you complete it becomes done.

class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

    def complete(self):
        self.done = True