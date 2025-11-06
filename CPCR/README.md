# CPCR Server Skeleton

This repository hosts the initial Django backend skeleton for the CPCR project. It
implements a clear module structure so that administrators can configure
processing scripts via the Django admin, while the desktop client interacts with
the server using RESTful APIs and WebSocket notifications.

## Features

- Django project (`cpcr`) prepared for Python 3.9+ with REST framework, Celery
  and Channels integration points.
- Admin models for task categories, projects, scripts and parameter presets to
  allow non-developers to update processing logic.
- REST API endpoints for querying configuration metadata and submitting
  processing tasks.
- WebSocket consumer for broadcasting task status updates to the PyQt client.
- Celery application scaffold ready for asynchronous processing workers.

## Project Layout

```
CPCR/
├── apps/
│   ├── configurations/        # Admin-managed metadata for processing scripts
│   └── tasks/                 # Task submission models, APIs and WebSocket consumer
├── cpcr/                      # Django project settings and ASGI/WSGI entrypoints
├── manage.py                  # Django management utility
├── requirements.txt           # Recommended dependencies
└── README.md
```

## Next Steps

1. Install dependencies into a Python 3.9 virtual environment: `pip install -r
   requirements.txt`.
2. Run `python manage.py migrate` to create the initial database schema.
3. Create a superuser with `python manage.py createsuperuser` and login to the
   Django admin to configure task categories, projects and scripts.
4. Implement Celery tasks that use the metadata to orchestrate NAS downloads,
   script execution and results publication.
5. Extend the WebSocket consumer to stream real task progress and integrate the
   PyQt client with both REST and WebSocket APIs.
