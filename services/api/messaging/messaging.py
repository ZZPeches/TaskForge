import pika
import json
from django.conf import settings
from django.forms.models import model_to_dict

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

    channel.queue_declare(
        queue = 'results',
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

    channel.queue_bind(
        exchange = 'tasks',
        queue = 'results',
        routing_key = 'result'
    )

def send_task(task):
    print("ENTRANDO EN SEND_TASK", flush=True)

    connection = get_connection()
    channel = connection.channel()

    data = model_to_dict(task)
    data = json.dumps(data)

    print("BODY:", repr(data), flush=True)
    print("BODY TYPE:", type(data), flush=True)
    print("BODY LENGTH:", len(data), flush=True)

    channel.basic_publish(
        exchange='tasks',
        routing_key=task.activity_type,
        body=data,
        properties=pika.BasicProperties(
            delivery_mode=2,
            content_type="application/json"
        )
    )

    print("MENSAJE PUBLICADO", flush=True)
