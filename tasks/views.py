from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm

from django.contrib.auth.forms import UserCreationForm


def register(request):

    form = UserCreationForm(request.POST or None)

    if request.method == 'POST':

        if form.is_valid():
            form.save()
            return redirect('login')

    return render(
        request,
        'tasks/register.html',
        {'form': form}
    )

# READ
@login_required
def home(request):

    tasks = Task.objects.filter(
        user=request.user
    )

    search = request.GET.get('search', '')

    priority = request.GET.get('priority', '')

    total = tasks.count()

    completed = tasks.filter(
        completed=True
    ).count()

    pending = total - completed

    if search:
        tasks = tasks.filter(
            title__icontains=search
        )

    if priority:
        tasks = tasks.filter(
            priority=priority
        )

    tasks = tasks.order_by('deadline')

    context = {
        'tasks': tasks,
        'total': total,
        'completed': completed,
        'pending': pending
    }

    return render(
        request,
        'tasks/home.html',
        context
    )

# CREATE
@login_required
def add_task(request):

    form = TaskForm(request.POST or None)

    if request.method == 'POST':

        if form.is_valid():

            task = form.save(commit=False)
            task.user = request.user
            task.save()

            return redirect('home')

    return render(
        request,
        'tasks/task_form.html',
        {'form': form}
    )


# UPDATE
@login_required
def edit_task(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    form = TaskForm(
        request.POST or None,
        instance=task
    )

    if request.method == 'POST':

        if form.is_valid():
            form.save()
            return redirect('home')

    return render(
        request,
        'tasks/task_form.html',
        {'form': form}
    )


# DELETE
@login_required
def delete_task(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        task.delete()
        return redirect('home')

    return render(
        request,
        'tasks/confirm_delete.html',
        {'task': task}
    )