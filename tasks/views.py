from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def home(requeat):
    return HttpResponse("Hello TAsk Management ")

def show_task(request):
    return HttpResponse("ShowTask")