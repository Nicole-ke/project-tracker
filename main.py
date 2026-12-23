import argparse
from models.user import User
from models.project import Project
from models.task import Task
from storage import save_users, load_users

# Set up the commands
parser = argparse.ArgumentParser()
commands = parser.add_subparsers(dest="command")

add_user = commands.add_parser("add-user", help="Add a new user")
add_user.add_argument("--name", required=True)
add_user.add_argument("--email", required=True)

list_users = commands.add_parser("list-users", help="Show all users")

add_project = commands.add_parser("add-project", help="Add a project to a user")
add_project.add_argument("--user", required=True)
add_project.add_argument("--title", required=True)

add_task = commands.add_parser("add-task", help="Add a task to a project")
add_task.add_argument("--project", required=True)
add_task.add_argument("--title", required=True)

complete_task = commands.add_parser("complete-task", help="Mark a task as done")
complete_task.add_argument("--title", required=True)

args = parser.parse_args()

# Get the saved users
users = load_users()

# Do what the person asked
if args.command == "add-user":
    user = User(args.name, args.email)
    users.append(user)
    save_users(users)
    print("User added:", user.name)

elif args.command == "list-users":
    for user in users:
        print(user.name, user.email)

elif args.command == "add-project":
    for user in users:
        if user.name == args.user:
            project = Project(args.title)
            user.add_project(project)
            save_users(users)
            print("Project added:", project.title)

elif args.command == "add-task":
    for user in users:
        for project in user.projects:
            if project.title == args.project:
                task = Task(args.title)
                project.add_task(task)
                save_users(users)
                print("Task added:", task.title)

elif args.command == "complete-task":
    for user in users:
        for project in user.projects:
            for task in project.tasks:
                if task.title == args.title:
                    task.complete()
                    save_users(users)
                    print("Task done:", task.title)

else:
    parser.print_help()