from __future__ import annotations

from rest_framework import mixins, viewsets

from .models import ProcessingScript, Project, TaskCategory
from .serializers import (
    ProcessingScriptSerializer,
    ProjectSerializer,
    TaskCategorySerializer,
)


class TaskCategoryViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = TaskCategory.objects.all()
    serializer_class = TaskCategorySerializer


class ProjectViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = Project.objects.select_related("default_category").all()
    serializer_class = ProjectSerializer


class ProcessingScriptViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = (
        ProcessingScript.objects.select_related("category", "project")
        .prefetch_related("presets")
        .all()
    )
    serializer_class = ProcessingScriptSerializer
