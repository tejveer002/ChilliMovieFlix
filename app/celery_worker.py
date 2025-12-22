import os
from celery import Celery
from app import create_app

flask_app = create_app()

def make_celery():
    broker = os.getenv('REDIS_URL', 'redis://redis:6379/0')
    celery = Celery(flask_app.import_name, broker=broker)
    celery.conf.update(flask_app.config)

    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with flask_app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask
    return celery

celery = make_celery()

@celery.task
def add(x, y):
    return x + y