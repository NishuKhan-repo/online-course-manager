from django.shortcuts import render, HttpResponse
from .templates import *
# Create your views here.
def home(request):
    return render(request, 'base.html')