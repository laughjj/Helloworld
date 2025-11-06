from __future__ import annotations

from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import TaskRequest
from .serializers import TaskRequestCreateSerializer, TaskRequestSerializer


class TaskRequestViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    queryset = TaskRequest.objects.select_related("category", "project", "script").all()

    def get_serializer_class(self):  # type: ignore[override]
        if self.action == "create":
            return TaskRequestCreateSerializer
        return TaskRequestSerializer

    def perform_create(self, serializer):  # type: ignore[override]
        task = serializer.save(
            created_by=self.request.user if self.request.user.is_authenticated else None
        )
        task.status = TaskRequest.Status.QUEUED
        task.save(update_fields=["status", "updated_at"])
        try:
            from .tasks import execute_task

            execute_task.delay(str(task.id))
        except Exception:  # pragma: no cover - Celery optional during scaffolding
            pass

    @action(detail=True, methods=["post"], url_path="cancel")
    def cancel(self, request, *args, **kwargs):  # type: ignore[override]
        task: TaskRequest = self.get_object()
        if task.status not in {TaskRequest.Status.RECEIVED, TaskRequest.Status.QUEUED, TaskRequest.Status.RUNNING}:
            return Response({"detail": "Task can no longer be cancelled."}, status=status.HTTP_400_BAD_REQUEST)
        task.status = TaskRequest.Status.CANCELLED
        task.save(update_fields=["status", "updated_at"])
        return Response(TaskRequestSerializer(task).data)
