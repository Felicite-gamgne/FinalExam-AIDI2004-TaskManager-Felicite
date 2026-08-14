# Final Exam AIDI 2004 - Felicite Gamgne Domgue

class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.current_id = 1

    def addTask(self, title, priority):
        task_id = self.current_id
        self.tasks[task_id] = {"title": title, "priority": priority}
        self.current_id += 1
        return task_id
