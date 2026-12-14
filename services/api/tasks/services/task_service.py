from tasks.models import Task
from workers.models import Worker
def create_task(name, description, activity_type):

    task = Task.objects.create(
        title = name,
        description = description,
        activity_type = activity_type
    )

    return task