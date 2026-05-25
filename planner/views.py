from django.shortcuts import render
from collections import defaultdict

TASKS = [
    {'title': 'Ранкова зарядка',    'time': '07:00', 'completed': True,  'category': "Здоров'я"},
    {'title': 'Сніданок',           'time': '08:00', 'completed': True,  'category': "Здоров'я"},
    {'title': 'Обід',               'time': '13:00', 'completed': False, 'category': "Здоров'я"},
    {'title': 'Підготувати звіт',   'time': '10:00', 'completed': False, 'category': 'Робота'},
    {'title': 'Нарада з командою',  'time': '11:30', 'completed': True,  'category': 'Робота'},
    {'title': 'Відповісти на листи','time': '15:00', 'completed': False, 'category': 'Робота'},
    {'title': 'Пройти урок Django', 'time': '19:00', 'completed': False, 'category': 'Навчання'},
    {'title': 'Читання книги',      'time': '21:00', 'completed': False, 'category': 'Навчання'},
]


def tasks_view(request):
    grouped = defaultdict(list)
    for task in TASKS:
        grouped[task['category']].append(task)

    return render(request, 'planner/tasks.html', {
        'tasks': TASKS,
        'grouped_tasks': dict(grouped),
    })
