from django.db import models

# Create your models here.
class Worker(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length = 255, default = id)
    activity_type = models.CharField(max_length = 255, choices = [('gpu','GPU'),
                                                                  ('cpu','CPU'),
                                                                  ('io','IO')],
                                                                  default = 'cpu')
    is_available = models.BooleanField(default = True)
    ip_address = models.GenericIPAddressField(default = "127.0.0.1")
    port = models.IntegerField(default = 9000)
