from django.shortcuts import render
from django.http import HttpResponse

def students(request):

    studentsList = [
        {'id':1, 'name': 'akshay', 'branch':'computer science'}
    ]
    return HttpResponse(studentsList)