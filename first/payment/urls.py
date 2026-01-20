from django.urls import path
from . import views

urlpatterns = [
    path('esewa/', views.esewa),
    path('khalti/', views.khalti),
]