from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return render (request ,"scoop_app/home.html")
def about(request):
    return render (request ,"scoop_app/about.html")
def products(request):
    return render (request ,"scoop_app/products.html")
def contact(request):
    return render (request ,"scoop_app/contact.html")