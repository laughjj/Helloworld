from __future__ import annotations

from rest_framework import serializers

from .models import ProcessingScript, Project, ScriptParameterPreset, TaskCategory


class TaskCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskCategory
        fields = ["id", "name", "description"]


class ProjectSerializer(serializers.ModelSerializer):
    default_category = TaskCategorySerializer(read_only=True)

    class Meta:
        model = Project
        fields = ["id", "name", "description", "default_category"]


class ScriptParameterPresetSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScriptParameterPreset
        fields = ["id", "name", "parameters", "description"]


class ProcessingScriptSerializer(serializers.ModelSerializer):
    category = TaskCategorySerializer(read_only=True)
    project = ProjectSerializer(read_only=True)
    presets = ScriptParameterPresetSerializer(many=True, read_only=True)

    class Meta:
        model = ProcessingScript
        fields = [
            "id",
            "name",
            "display_name",
            "category",
            "project",
            "entrypoint",
            "parameters_schema",
            "default_parameters",
            "required_files",
            "timeout_seconds",
            "is_active",
            "notes",
            "presets",
        ]
