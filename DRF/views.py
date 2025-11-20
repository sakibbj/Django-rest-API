from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def students(request):
    students = [
        {
            'id': 101,
            'name': 'Sakib',
            'age': 25,
        }
    ]
    return HttpResponse( students)



