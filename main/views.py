from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.models import User
import os


# Create your views here.

def index(request):
    return render(request, "main/index.html")

def create_admin(request):
    if os.getenv('CREATE_ADMIN') == "1":
        from django.contrib.auth.models import User
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(username='admin', password='8803332605cC')