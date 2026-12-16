from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from tasks import views as task_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", RedirectView.as_view(pattern_name="login"), name="home"),
    path("dashboard/", task_views.dashboard_view, name="dashboard"),
    path("", include("tasks.urls")),
]
