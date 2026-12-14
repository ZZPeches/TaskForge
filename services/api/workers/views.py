from django.shortcuts import render

# Create your views here.
def worker_list(request):
    return render(request, 'worker-list.html')