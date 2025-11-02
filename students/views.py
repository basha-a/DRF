from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def students(request):
    students=[
        {
            "name":"basha",
            "age": 22
        }
    ]
    return HttpResponse(students)