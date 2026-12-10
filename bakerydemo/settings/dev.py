from .base import *  # noqa: F403, F401

DEBUG = True

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# WAGTAILADMIN_BASE_URL required for notification emails (was BASE_URL before Wagtail 5)
WAGTAILADMIN_BASE_URL = 'http://localhost:8000'

ALLOWED_HOSTS = ['*']
