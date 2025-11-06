from __future__ import annotations

from django.contrib import admin

from .models import TaskRequest


@admin.register(TaskRequest)
class TaskRequestAdmin(admin.ModelAdmin):
    list_display = ("title", "project", "category", "script", "status", "created_at")
    list_filter = ("status", "category", "project")
    search_fields = ("title", "parameters")
    readonly_fields = ("created_at", "updated_at", "result_payload", "error_message")
    ordering = ("-created_at",)
