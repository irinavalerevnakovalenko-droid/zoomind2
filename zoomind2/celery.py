import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zoomind2.settings')
app = Celery('zoomind2')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

