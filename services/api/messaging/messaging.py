import pika
import json
from django.conf import settings

def get_connection():
    connection = pika.BlockingConnection(pika.URLParameters(settings.RABBITMQ_URL))
    return connection

def create_topology(channel):
    channel.exchange_declare(
        exchange = 'tasks',
        exchange_type = 'direct',
        durable = True,
        auto_delete = False
    )

    channel.queue_declare(
        queue = 'CPU_queue',
        durable = True,
        exclusive = False,
        auto_delete = False
    )

    channel.queue_declare(
        queue = 'GPU_queue',
        durable = True,
        exclusive = False,
        auto_delete = False
    )

    channel.queue_declare(
        queue = 'IO_queue',
        durable = True,
        exclusive = False,
        auto_delete = False
    )

    channel.queue_bind(
        exchange = 'tasks',
        queue = 'CPU_queue',
        routing_key = 'CPU'
    )

    channel.queue_bind(
        exchange = 'tasks',
        queue = 'GPU_queue',
        routing_key = 'GPU'
    )

    channel.queue_bind(
        exchange = 'tasks',
        queue = 'IO_queue',
        routing_key = 'IO'
    )

def send_task(task):

    connection = get_connection()
    channel = connection.channel()

    channel.basic_publish(
        exchange = 'tasks',
        routing_key = task.task_type,
        body = task.to_json(),
    )
