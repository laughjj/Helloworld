from __future__ import annotations

import uuid

from django.conf import settings
from django.db import models

from apps.configurations.models import ProcessingScript, Project, TaskCategory


class TaskRequest(models.Model):
    """Represents a task submission initiated from the desktop client."""

    class Status(models.TextChoices):
        RECEIVED = "received", "Received"
        QUEUED = "queued", "Queued"
        RUNNING = "running", "Running"
        SUCCESS = "success", "Success"
        FAILURE = "failure", "Failure"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200, help_text="Human readable title provided by the client.")
    category = models.ForeignKey(TaskCategory, on_delete=models.PROTECT, related_name="tasks")
    project = models.ForeignKey(Project, on_delete=models.PROTECT, related_name="tasks")
    script = models.ForeignKey(
        ProcessingScript,
        on_delete=models.PROTECT,
        related_name="tasks",
        null=True,
        blank=True,
    )
    parameters = models.JSONField(default=dict, blank=True)
    source_path = models.CharField(
        max_length=500,
        blank=True,
        help_text="NAS or remote path containing the data required by the task.",
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.RECEIVED)
    result_payload = models.JSONField(default=dict, blank=True)
    error_message = models.TextField(blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="submitted_tasks",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:  # pragma: no cover - human readable
        return f"{self.title} ({self.get_status_display()})"
