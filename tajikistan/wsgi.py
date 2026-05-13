"""
WSGI config for tajikistan project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tajikistan.settings')

application = get_wsgi_application()
