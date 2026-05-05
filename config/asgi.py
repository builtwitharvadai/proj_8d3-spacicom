"""
ASGI config for Spacicom project.

It exposes the ASGI callable as a module-level variable named ``application``.
Enables async support for WebSockets and async views.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.prod")

application = get_asgi_application()
