import json
from .messaging import get_connection
from tasks.services.task_service import proccess_result

def consume_results():

    conn = get_connection()
    channel = conn.channel()

    channel.basic_qos(prefetch_count = 10)

    channel.basic_consume(
        queue = 'results',
        on_message_callback = callback,
        auto_ack = False
    )

    print(" [*] Waiting for results. To exit press CTRL+C")
    channel.start_consuming()

def callback(channel, method, properties, body):

    try:
        data = json.loads(body)

        proccess_result(data)

        channel.basic_ack(
            delivery_tag = method.delivery_tag
        )

    except Exception as e:
        print(f"Error processing result: {e}")

        channel.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )
