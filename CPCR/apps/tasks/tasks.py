from __future__ import annotations

import logging
from typing import Any

from celery import shared_task

from .models import TaskRequest

logger = logging.getLogger(__name__)


@shared_task(bind=True)
def execute_task(self, task_id: str) -> dict[str, Any]:  # type: ignore[override]
    """Placeholder Celery task that updates the TaskRequest status lifecycle."""

    try:
        task = TaskRequest.objects.get(id=task_id)
    except TaskRequest.DoesNotExist:  # pragma: no cover - defensive programming
        logger.warning("TaskRequest %s no longer exists", task_id)
        return {"status": "missing"}

    task.status = TaskRequest.Status.RUNNING
    task.save(update_fields=["status", "updated_at"])

    # TODO: integrate NAS download, script execution and Redis result storage.
    task.result_payload = {"message": "Task executed successfully."}
    task.status = TaskRequest.Status.SUCCESS
    task.save(update_fields=["status", "result_payload", "updated_at"])

    return {"status": task.status, "result": task.result_payload}
