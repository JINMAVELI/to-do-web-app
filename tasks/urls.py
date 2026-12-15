from django.urls import path

from . import views

urlpatterns = [
    path("lists/", views.list_list, name="list_list"),
    path("lists/create/", views.list_create, name="list_create"),
    path("lists/<int:pk>/", views.list_detail, name="list_detail"),
    path("lists/<int:pk>/edit/", views.list_update, name="list_update"),
    path("lists/<int:pk>/delete/", views.list_delete, name="list_delete"),
    path(
        "lists/<int:list_pk>/tasks/create/",
        views.task_create,
        name="task_create",
    ),
    path("tasks/<int:pk>/edit/", views.task_update, name="task_update"),
    path("tasks/<int:pk>/delete/", views.task_delete, name="task_delete"),
    path(
        "tasks/<int:pk>/toggle/",
        views.task_toggle_complete,
        name="task_toggle_complete",
    ),
]
