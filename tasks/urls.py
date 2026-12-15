
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('my-tasks/', views.task_detail_view, name='task_detail'),
    path('my-lists/', views.lists_view, name='lists'),
]