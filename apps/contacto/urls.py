from django.urls import path
from .views import ContactoCreateView
from . import views

app_name = 'apps.contacto'

urlpatterns = [
    path('', ContactoCreateView.as_view(), name='contacto'),
    path('acerca/', views.acerca_de, name='acerca_de'),
]
