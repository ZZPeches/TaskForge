from tasks.models import Task
from django.db import transaction
from workers.models import Worker
from messaging.messaging import send_task

@transaction.atomic
def create_task(name, description, activity_type):

    task = Task.objects.create(
        title = name,
        description = description,
        activity_type = activity_type
    )

    transaction.on_commit(
        lambda: send_task(task)
    )

    return task