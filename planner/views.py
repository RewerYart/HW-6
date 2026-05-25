from collections import defaultdict

from django.shortcuts import render, redirect

from .forms import TaskForm
from .storage import TaskStorage

storage = TaskStorage()


def tasks_view(request):
    tasks = storage.all()
    grouped = defaultdict(list)
    for task in tasks:
        grouped[task['category']].append(task)
    return render(request, 'planner/tasks.html', {
        'tasks': tasks,
        'grouped_tasks': dict(grouped),
        'form': TaskForm(),
    })


def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            storage.add({
                'title': form.cleaned_data['title'],
                'time': form.cleaned_data['time'].strftime('%H:%M'),
                'category': form.cleaned_data['category'],
            })
    return redirect('tasks')


def delete_task(request, task_id):
    if request.method == 'POST':
        storage.delete(task_id)
    return redirect('tasks')


def toggle_task(request, task_id):
    if request.method == 'POST':
        storage.toggle(task_id)
    return redirect('tasks')


def edit_task(request, task_id):
    task = storage.get(task_id)
    if task is None:
        return redirect('tasks')
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            storage.update(task_id, {
                'title': form.cleaned_data['title'],
                'time': form.cleaned_data['time'].strftime('%H:%M'),
                'category': form.cleaned_data['category'],
            })
            return redirect('tasks')
    else:
        form = TaskForm(initial={
            'title': task['title'],
            'time': task['time'],
            'category': task['category'],
        })
    return render(request, 'planner/edit.html', {'form': form, 'task': task})
