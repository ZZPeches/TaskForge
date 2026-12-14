from django.urls import path
from . import views

urlpatterns = [
    path("", views.worker_list, name = 'worker-list')
]