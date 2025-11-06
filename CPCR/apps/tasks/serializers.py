from __future__ import annotations

from rest_framework import serializers

from apps.configurations.serializers import (
    ProcessingScriptSerializer,
    ProjectSerializer,
    TaskCategorySerializer,
)

from .models import TaskRequest


class TaskRequestSerializer(serializers.ModelSerializer):
    category = TaskCategorySerializer(read_only=True)
    project = ProjectSerializer(read_only=True)
    script = ProcessingScriptSerializer(read_only=True)

    class Meta:
        model = TaskRequest
        fields = [
            "id",
            "title",
            "category",
            "project",
            "script",
            "parameters",
            "source_path",
            "status",
            "result_payload",
            "error_message",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "status",
            "result_payload",
            "error_message",
            "created_at",
            "updated_at",
        ]


class TaskRequestCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskRequest
        fields = [
            "title",
            "category",
            "project",
            "script",
            "parameters",
            "source_path",
        ]

    def validate(self, attrs):  # type: ignore[override]
        script = attrs.get("script")
        category = attrs.get("category")
        if script and category and script.category_id != category.id:
            raise serializers.ValidationError("Selected script does not belong to the chosen category.")
        project = attrs.get("project")
        if script and project and script.project_id and script.project_id != project.id:
            raise serializers.ValidationError("Selected script is not configured for the chosen project.")
        return attrs
