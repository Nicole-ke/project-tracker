# Project Tracker

This is a small tool that helps a team keep track of their work. You can add users, give them projects, add tasks and mark the tasks as done. It saves everything in a file, so nothing is lost when you close it.

## Set up

```bash
pipenv install
```

## Commands

```bash
pipenv run python main.py add-user --name "Nicole" --email "nicole@mail.com"
pipenv run python main.py list-users
pipenv run python main.py add-project --user "Nicole" --title "CLI Tool"
pipenv run python main.py add-task --project "CLI Tool" --title "Write code"
pipenv run python main.py complete-task --title "Write code"
pipenv run python main.py list-projects --user "Nicole"
```

## Run the tests

```bash
pipenv run python -m pytest
```

## Known issues

 Two tasks with the same title are both completed at once.

