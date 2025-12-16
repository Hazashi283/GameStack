from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

#def index(request):
 #   return render(request, "web/public_html/home.html")

def index(request):
    return HttpResponse("olá")
