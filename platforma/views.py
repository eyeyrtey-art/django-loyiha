from django.shortcuts import render
from django.http import HttpResponse
from .models import Tovar
# templates

def home(request):
    narsalar = Tovar.object.all()
    return render(request, 'home.html', {"narsalar":narsalar})

