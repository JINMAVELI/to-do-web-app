from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ListForm, TaskForm
from .models import List, Task



@login_required
def dashboard_view(request):
    tasks = Task.objects.filter(list__owner=request.user)
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status=Task.STATUS_DONE).count()
    pending_tasks = total_tasks - completed_tasks

    return render(
        request,
        "tasks/dashboard.html",
        {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "pending_tasks": pending_tasks,
        },
    )

@login_required
def list_list(request):
    lists = List.objects.filter(owner=request.user)
    return render(request, "lists/list_list.html", {"lists": lists})


@login_required
def list_create(request):
    if request.method == "POST":
        form = ListForm(request.POST)
        if form.is_valid():
            task_list = form.save(commit=False)
            task_list.owner = request.user
            task_list.save()
            return redirect("list_detail", pk=task_list.pk)
    else:
        form = ListForm()
    return render(request, "lists/list_form.html", {"form": form})


@login_required
def list_detail(request, pk):
    task_list = get_object_or_404(List, pk=pk, owner=request.user)
    tasks = task_list.tasks.all()
    return render(
        request,
        "lists/list_detail.html",
        {"list": task_list, "tasks": tasks},
    )


@login_required
def list_update(request, pk):
    task_list = get_object_or_404(List, pk=pk, owner=request.user)
    if request.method == "POST":
        form = ListForm(request.POST, instance=task_list)
        if form.is_valid():
            form.save()
            return redirect("list_detail", pk=task_list.pk)
    else:
        form = ListForm(instance=task_list)
    return render(
        request,
        "lists/list_form.html",
        {"form": form, "list": task_list},
    )


@login_required
@require_POST
def list_delete(request, pk):
    task_list = get_object_or_404(List, pk=pk, owner=request.user)
    task_list.delete()
    return redirect("list_list")


@login_required
def task_create(request, list_pk):
    task_list = get_object_or_404(List, pk=list_pk, owner=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.list = task_list
            task.save()
            return redirect("list_detail", pk=task_list.pk)
    else:
        form = TaskForm()
    return render(
        request,
        "tasks/task_form.html",
        {"form": form, "list": task_list},
    )


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, list__owner=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("list_detail", pk=task.list.pk)
    else:
        form = TaskForm(instance=task)
    return render(
        request,
        "tasks/task_form.html",
        {"form": form, "list": task.list, "task": task},
    )


@login_required
@require_POST
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, list__owner=request.user)
    list_pk = task.list.pk
    task.delete()
    return redirect("list_detail", pk=list_pk)


@login_required
@require_POST
def task_toggle_complete(request, pk):
    task = get_object_or_404(Task, pk=pk, list__owner=request.user)
    if task.status == Task.STATUS_DONE:
        task.status = Task.STATUS_TODO
    else:
        task.status = Task.STATUS_DONE
    task.save()
    return redirect("list_detail", pk=task.list.pk)
