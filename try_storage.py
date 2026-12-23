from models.user import User
from models.project import Project
from models.task import Task
from storage import save_users, load_users

user = User("Alex", "alex@mail.com")
project = Project("CLI Tool")
task = Task("Write code")

project.add_task(task)
user.add_project(project)
save_users([user])

users = load_users()
print(users[0].name)
print(users[0].projects[0].title)
print(users[0].projects[0].tasks[0].title)