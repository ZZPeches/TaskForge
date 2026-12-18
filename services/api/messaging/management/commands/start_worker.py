from django.core.management.base import BaseCommand
from messaging.results_consumer import consume_results

class Command(BaseCommand):

    help = "Consume task results from RabbitMQ"

    def handle(self, *args, **options):
        consume_results()