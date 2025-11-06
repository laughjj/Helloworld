from __future__ import annotations

from django.urls import path

from .consumers import TaskStatusConsumer

websocket_urlpatterns = [
    path("ws/tasks/status/", TaskStatusConsumer.as_asgi()),
]
