
class Task:
    def __init__(self, task_id, title, description=""):
        self.__task_id = task_id
        self.__title = title
        self.__description = description
        self.__completed = False

    @property
    def task_id(self):
        return self.__task_id

    @property
    def title(self):
        return self.__title

    @property
    def description(self):
        return self.__description

    @property
    def completed(self):
        return self.__completed

    def update(self, title, description):
        self.__title = title
        self.__description = description

    def mark_completed(self):
        self.__completed = True

    def to_dict(self):
        return {
            "id": self.__task_id,
            "title": self.__title,
            "description": self.__description,
            "completed": self.__completed
        }


class PriorityTask(Task):
    def __init__(self, task_id, title, description="", priority="Normal"):
        super().__init__(task_id, title, description)
        self.priority = priority

    def to_dict(self):
        data = super().to_dict()
        data["priority"] = self.priority
        return data
