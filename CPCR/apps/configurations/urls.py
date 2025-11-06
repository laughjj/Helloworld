from __future__ import annotations

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ProcessingScriptViewSet, ProjectViewSet, TaskCategoryViewSet

router = DefaultRouter()
router.register(r"categories", TaskCategoryViewSet, basename="task-category")
router.register(r"projects", ProjectViewSet, basename="project")
router.register(r"scripts", ProcessingScriptViewSet, basename="processing-script")

urlpatterns = [path("", include(router.urls))]
