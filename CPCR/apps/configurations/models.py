from __future__ import annotations

from django.core.validators import MinValueValidator
from django.db import models


class TaskCategory(models.Model):
    """High-level grouping that maps to front-end task choices."""

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Task Category"
        verbose_name_plural = "Task Categories"

    def __str__(self) -> str:  # pragma: no cover - human readable
        return self.name


class Project(models.Model):
    """Represents a logical project that groups scripts and datasets."""

    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    default_category = models.ForeignKey(
        "TaskCategory",
        related_name="projects",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
    )

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:  # pragma: no cover - human readable
        return self.name


class ProcessingScript(models.Model):
    """Metadata describing an executable processing script."""

    name = models.CharField(max_length=150, unique=True)
    display_name = models.CharField(max_length=150)
    category = models.ForeignKey("TaskCategory", on_delete=models.CASCADE, related_name="scripts")
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="scripts",
        null=True,
        blank=True,
    )
    entrypoint = models.CharField(
        max_length=255,
        help_text="Absolute path or module path to the script entrypoint.",
    )
    parameters_schema = models.JSONField(
        default=dict,
        blank=True,
        help_text="JSON schema describing the parameters required by the script.",
    )
    default_parameters = models.JSONField(
        default=dict,
        blank=True,
        help_text="JSON object providing default parameter values for quick submission.",
    )
    required_files = models.JSONField(
        default=list,
        blank=True,
        help_text="List of relative file paths expected within the uploaded archive.",
    )
    timeout_seconds = models.PositiveIntegerField(
        default=3600,
        validators=[MinValueValidator(60)],
        help_text="Hard timeout for the script execution in seconds.",
    )
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_name"]

    def __str__(self) -> str:  # pragma: no cover - human readable
        return self.display_name


class ScriptParameterPreset(models.Model):
    """Named parameter combinations maintained via the admin."""

    name = models.CharField(max_length=120)
    script = models.ForeignKey(
        ProcessingScript,
        on_delete=models.CASCADE,
        related_name="presets",
    )
    parameters = models.JSONField(default=dict, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        unique_together = ("name", "script")
        ordering = ["script", "name"]

    def __str__(self) -> str:  # pragma: no cover - human readable
        return f"{self.script.display_name}: {self.name}"
