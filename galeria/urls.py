from django.urls import path
from galeria.views import index, contato

urlpatterns = [
    path('', index, name='index'),
]