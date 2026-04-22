from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.models import User
import os


# Create your views here.

def index(request):
    return render(request, "main/index.html")

def create_admin(request):
    return HttpResponse("REACHED.")