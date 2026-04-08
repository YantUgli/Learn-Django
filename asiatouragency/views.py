from django.shortcuts import render
from django.http import HttpResponse
from .models import Tour
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required
def index(request):
    # return HttpResponse('Asia Tours Agency')
    tours = Tour.objects.all()
    context = {'tours': tours}
    return render(request, 'tours/index.html', context)

def indexDjango(request):
    return render(request, 'django_app/index.html')
