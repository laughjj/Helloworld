from __future__ import annotations

from django.contrib import admin

from .models import ProcessingScript, Project, ScriptParameterPreset, TaskCategory


@admin.register(TaskCategory)
class TaskCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "default_category")
    search_fields = ("name",)
    list_filter = ("default_category",)


class ScriptParameterPresetInline(admin.TabularInline):
    model = ScriptParameterPreset
    extra = 0


@admin.register(ProcessingScript)
class ProcessingScriptAdmin(admin.ModelAdmin):
    list_display = ("display_name", "category", "project", "entrypoint", "is_active")
    list_filter = ("category", "project", "is_active")
    search_fields = ("display_name", "name", "entrypoint")
    inlines = [ScriptParameterPresetInline]
    fieldsets = (
        (None, {"fields": ("name", "display_name", "category", "project", "is_active")}),
        (
            "Execution",
            {
                "fields": (
                    "entrypoint",
                    "timeout_seconds",
                    "required_files",
                )
            },
        ),
        (
            "Parameters",
            {
                "fields": (
                    "parameters_schema",
                    "default_parameters",
                )
            },
        ),
        ("Notes", {"fields": ("notes",)}),
    )


@admin.register(ScriptParameterPreset)
class ScriptParameterPresetAdmin(admin.ModelAdmin):
    list_display = ("name", "script")
    search_fields = ("name", "script__display_name")
    list_filter = ("script",)
