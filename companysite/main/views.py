from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def employee_directory(request):
    employees = [
        {'name': 'Alice Johnson', 'title': 'Software Engineer', 'salary': 85000, 'full_time': True},
        {'name': 'Bob Smith', 'title': 'Data Analyst', 'salary': 60000, 'full_time': False},
        {'name': 'Charlie Lee', 'title': 'Project Manager', 'salary': 95000, 'full_time': True},
    ]

    return render(request, 'employee_directory.html', {'employees': employees})
