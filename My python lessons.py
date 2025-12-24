import threading
import queue
import time
import random

# Класс задачи
class Task:
    def __init__(self, name, priority):
        self.name = name
        self.priority = priority

    def __lt__(self, other):
        return self.priority < other.priority  # чем меньше число, тем выше приоритет

    def run(self):
        print(f"🔹 Start task: {self.name}")
        time.sleep(random.uniform(0.5, 1.5))
        print(f"✅ Done: {self.name}")

# Планировщик задач (очень как в реальных ОС)
class TaskScheduler:
    def __init__(self):
        self.tasks = queue.PriorityQueue()
        self.lock = threading.Lock()

    def add_task(self, task):
        with self.lock:
            self.tasks.put(task)
            print(f"🟢 Task added: {task.name} (priority {task.priority})")

    def worker(self):
        while not self.tasks.empty():
            task = self.tasks.get()
            task.run()
            self.tasks.task_done()

    def start(self, workers=3):
        print(f"\n🚀 Starting {workers} worker threads...\n")
        threads = []
        for _ in range(workers):
            t = threading.Thread(target=self.worker)
            t.start()
            threads.append(t)
        for t in threads:
            t.join()
        print("\n🏁 All tasks completed!\n")

# Создание планировщика
scheduler = TaskScheduler()

# Добавление задач
tasks = [
    Task("Download file", 2),
    Task("Process data", 1),
    Task("Send email", 3),
    Task("Clean temp files", 4),
    Task("Save report", 2)
]

for t in tasks:
    scheduler.add_task(t)

# Запуск выполнения
scheduler.start()
