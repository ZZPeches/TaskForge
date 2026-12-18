from django.shortcuts import render, HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task

from tasks.services.task_service import create_task

# Create your views here.
def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'task-list.html', {'tasks': tasks})

@api_view(['GET'])
def task_detail_view(request, task_id):
    try:
        task = Task.objects.get(id = task_id)
    except Task.DoesNotExist:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

    return render(request, 'task-detail.html', {'task': task})


@api_view(['POST'])
def create_task_view(request):
    name = request.data.get("title")
    description = request.data.get("description")
    activity_type = request.data.get("activity_type")

    task = create_task(name, description, activity_type)

    return Response({
        'id' : task.id,
        'title' : task.title,
        'description' : task.description,
        'activity_type' : task.activity_type,
        'status' : task.status,
        'created_at' : task.created_at
    }, status = status.HTTP_201_CREATED)
