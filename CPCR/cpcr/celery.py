"""Celery application for CPCR."""
from __future__ import annotations

import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cpcr.settings")

app = Celery("cpcr")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()


@app.task(bind=True)
def debug_task(self, *args, **kwargs):  # type: ignore[override]
    """A simple debug task to verify Celery wiring."""
    print(f"Request: {self.request!r}")
