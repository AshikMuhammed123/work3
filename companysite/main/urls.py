from django.urls import path
from . import views

urlpatterns = [
    path('employees/', views.employee_directory, name='employee_directory'),
]
