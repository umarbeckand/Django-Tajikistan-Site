"""
ASGI config for tajikistan project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tajikistan.settings')

application = get_asgi_application()
