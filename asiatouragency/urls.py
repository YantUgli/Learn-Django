from django.urls import path
from .views import index, indexDjango

urlpatterns = [
    path('', index, name="index"),
    path('django', indexDjango, name="indexDjango")
]