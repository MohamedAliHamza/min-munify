import time

from .services import find_path

from celery import shared_task


@shared_task
def find_path_task(from_name: str, to_name: str):
    time.sleep(5)
    return find_path(from_name, to_name)
