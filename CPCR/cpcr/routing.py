"""Root routing configuration for Channels."""
from __future__ import annotations

from channels.routing import URLRouter
from django.urls import path

from apps.tasks.consumers import TaskStatusConsumer

websocket_urlpatterns = [
    path("ws/tasks/status/", TaskStatusConsumer.as_asgi()),
]

application = URLRouter(websocket_urlpatterns)
