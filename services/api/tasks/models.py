from django.db import models

# Create your models here.
class Task(models.Model):
    id = models.AutoField(primary_key = True)
    title = models.CharField(max_length = 255)
    description = models.TextField()
    activity_type = models.CharField(max_length = 50, choices = [('gpu','GPU'),
                                                                 ('cpu','CPU'),
                                                                 ('io','IO')],
                                                                 default = 'cpu')
    status = models.CharField(max_length = 50, choices = [('pending','Pending'),
                                                          ('in_progress','In Progress'),
                                                          ('completed','Completed')],
                                                          default = 'pending')
    created_at = models.DateTimeField(auto_now_add = True)