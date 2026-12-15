

from django.shortcuts import render
#Create views here 


from django.shortcuts import render


def dashboard_view(request):
    return render(request, 'tasks/dashboard.html')


def task_detail_view(request):
    return render(request, 'tasks/task_detail.html')


def lists_view(request):
    return render(request, 'tasks/lists.html')