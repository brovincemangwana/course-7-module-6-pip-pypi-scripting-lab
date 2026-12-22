class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def complete(self):
        self.completed = True


class User:
    def __init__(self, name, tasks=None):
        self.name = name
        self.tasks = tasks or []

    def find_task(self, title):
        return next((t for t in self.tasks if t.title == title), None)

    def add_task(self, title):
        if self.find_task(title):
            raise ValueError(f"Task '{title}' already exists for {self.name}")
        self.tasks.append(Task(title))

    def complete_task(self, title):
        task = self.find_task(title)
        if task is None:
            raise ValueError(f"Task '{title}' not found for {self.name}")
        task.complete()
