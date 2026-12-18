from django.shortcuts import render
from .models import Worker

# Create your views here.
def worker_list(request):
    workers = Worker.objects.all()
    return render(request, 'worker-list.html', {'workers': workers})

def worker_detail(request, worker_id):
    #TODO : Implement worker detail view
    return None