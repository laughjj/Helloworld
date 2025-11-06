from __future__ import annotations

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import TaskRequestViewSet

router = DefaultRouter()
router.register(r"requests", TaskRequestViewSet, basename="task-request")

urlpatterns = [path("", include(router.urls))]
