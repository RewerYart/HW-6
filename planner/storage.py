import json
from pathlib import Path

STORAGE_FILE = Path(__file__).resolve().parent.parent / 'tasks.json'


class TaskStorage:
    def _load(self):
        if not STORAGE_FILE.exists():
            return []
        with open(STORAGE_FILE, encoding='utf-8') as f:
            return json.load(f)

    def _save(self, tasks):
        with open(STORAGE_FILE, 'w', encoding='utf-8') as f:
            json.dump(tasks, f, ensure_ascii=False, indent=2)

    def all(self):
        return self._load()

    def get(self, task_id):
        return next((t for t in self._load() if t['id'] == task_id), None)

    def add(self, data):
        tasks = self._load()
        new_id = max((t['id'] for t in tasks), default=0) + 1
        tasks.append({'id': new_id, 'completed': False, **data})
        self._save(tasks)

    def update(self, task_id, data):
        tasks = self._load()
        for task in tasks:
            if task['id'] == task_id:
                task.update(data)
                break
        self._save(tasks)

    def delete(self, task_id):
        tasks = [t for t in self._load() if t['id'] != task_id]
        self._save(tasks)

    def toggle(self, task_id):
        tasks = self._load()
        for task in tasks:
            if task['id'] == task_id:
                task['completed'] = not task['completed']
                break
        self._save(tasks)
