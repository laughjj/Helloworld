from __future__ import annotations

from django.apps import AppConfig


class ConfigurationsConfig(AppConfig):
    """Application configuration for administrative script metadata."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.configurations"
    verbose_name = "Processing Configurations"
