from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    peoples=[
        {"name" : "arpan", "age": 23},
        {"name" : "ronish", "age": 22},
        {"name" : "dipesh", "age": 13},
        {"name" : "dipanshu", "age": 17},
        {"name" : "sandeep", "age": 63},
    ]

    vegetables = ['Pumpkin', 'Tomato', 'Potato']

    return render(request, "home/index.html" , context={'page':'Django 2026 Tutorial', 'peoples' : peoples, 'vegetables': vegetables})

def about(request):
    context = {'page' : 'about'}
    return render(request, "home/about.html", context)

def contact(request):
    context = {'page' : 'contact'}
    return render(request, "home/contact.html", context)

def success_page(request):
    return HttpResponse("<h1>This is a success page</h1>") 
