import json
from models.user import User
from models.project import Project
from models.task import Task


def save_users(users):
    data = []
    for user in users:
        user_data = {"name": user.name, "email": user.email, "projects": []}
        for project in user.projects:
            project_data = {"title": project.title, "tasks":[]}
            for task in project.tasks:
                project_data["tasks"].append({"title": task.title, "done": task.done})
            user_data["projects"].append(project_data)
        data.append(user_data)

    with open ("data.json", "w") as file:
        json.dump(data, file, indent=4)


def load_users():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []

    
    users = []
    for user_data in data:
        user = User(user_data["name"], user_data["email"])
        for project_data in user_data["projects"]:
            project = Project(project_data["title"])
            for task_data in project_data["tasks"]:
                task = Task(task_data["title"])
                task.done = task_data["done"]
                project.add_task(task)
            user.add_project(project)
        users.append(user)
    return users
                
