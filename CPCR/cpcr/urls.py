"""CPCR URL configuration."""
from __future__ import annotations

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/configurations/", include("apps.configurations.urls")),
    path("api/tasks/", include("apps.tasks.urls")),
]
