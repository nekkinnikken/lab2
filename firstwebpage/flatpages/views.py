from django.shortcuts import render
from django.http import HttpResponse

def home(request):

    return render(request, 'index.html')  # ← index.html без пути

def hello(request):
    return HttpResponse('Привет, Мир!')

def static_handler(request):
    return render(request, 'static_handler.html')
def static_handler(request):
    return render(request, 'static_handler.html')