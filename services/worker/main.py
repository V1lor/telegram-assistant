from celery import Celery
from common.config import settings


celery_app = Celery("worker", broker=settings.REDIS_URL)

@celery_app.task
def test_task():
    return "Celery is working!"