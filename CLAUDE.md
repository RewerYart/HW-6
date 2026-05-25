# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Проект

Python ООП Домашнє завдання 6 — Django-планувальник задач на день без БД. Задачі хардкодовані у view, групуються за категорією, відображаються з чергуванням фону через `{% cycle %}`.

## Команди

```powershell
python manage.py runserver   # запуск сервера (за замовчуванням порт 8000)
python manage.py check       # перевірка конфігурації
```

Сторінка доступна за `/tasks/`.

## Архітектура

**Проект:** `hw6/` (settings.py, urls.py)  
**Застосунок:** `planner/` — зареєстрований в `INSTALLED_APPS`

| Файл | Роль |
|------|------|
| `planner/views.py` | Константа `TASKS` (список словників) + `tasks_view`: групує за категорією через `defaultdict`, передає `tasks` і `grouped_tasks` у шаблон |
| `planner/urls.py` | Один маршрут: `'' → tasks_view` |
| `planner/templates/planner/tasks.html` | Групування `{% for category, task_list in grouped_tasks.items %}`, нумерований список `<ol>`, `{% cycle %}` для фону рядків, `{% resetcycle %}` між категоріями, `{% if task.completed %}` для закреслення |

**Task-словник:** `title`, `time` (HH:MM), `completed` (bool), `category`.

**Порожній стан:** якщо `tasks` порожній — шаблон виводить "На сьогодні задач немає".
