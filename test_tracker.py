from models.user import User
from models.project import Project
from models.task import Task
from storage import save_users, load_users


def test_user_has_name_and_email():
    user = User("Nicole", "nicole@mail.com")
    assert user.name == "Nicole"
    assert user.email == "nicole@mail.com"


def test_add_project_to_user():
    user = User("Nicole", "nicole@mail.com")
    project = Project("CLI Tool")
    user.add_project(project)
    assert len(user.projects) == 1


def test_complete_task():
    task = Task("Write code")
    task.complete()
    assert task.done == True


def test_save_and_load(tmp_path, monkeypatch):
    # Use an empty test folder so my real data.json is safe
    monkeypatch.chdir(tmp_path)
    user = User("Nicole", "nicole@mail.com")
    save_users([user])
    users = load_users()
    assert users[0].name == "Nicole"


def test_load_when_there_is_no_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert load_users() == []