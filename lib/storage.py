import json
import os

from lib.models import Task, User


def load_users(path):
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    return {
        name: User(name, [Task(**task) for task in tasks])
        for name, tasks in data.items()
    }


def save_users(path, users):
    data = {name: [vars(t) for t in user.tasks] for name, user in users.items()}
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
