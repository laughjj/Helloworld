from __future__ import annotations

from django.apps import AppConfig


class TasksConfig(AppConfig):
    """App configuration for task orchestration."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.tasks"
    verbose_name = "Processing Tasks"
