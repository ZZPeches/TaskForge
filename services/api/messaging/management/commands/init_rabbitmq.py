from django.core.management.base import BaseCommand
import messaging.messaging as messaging

class Command(BaseCommand):
    help = 'Initialize RabbitMQ topology'

    def handle(self, *args, **kwargs):
        connection = messaging.get_connection()
        try:
            channel = connection.channel()
            messaging.create_topology(channel)
            self.stdout.write(self.style.SUCCESS('RabbitMQ topology initialized successfully.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error initializing RabbitMQ topology: {e}'))
        finally:
            connection.close()