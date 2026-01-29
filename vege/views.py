from django.shortcuts import render, redirect
from .models import *
from django.http import HttpResponse
from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404
from .models import Receipe
from django.contrib.auth.models import User
from django.contrib.auth import authenticate , login


# Create your views here.
def receipes(request):
    if request.method == "POST":
        data = request.POST
        receipe_image= request.FILES.get('receipe_image')
        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')
        
   
        Receipe.objects.create(
            receipe_image= receipe_image,
            receipe_name= receipe_name,
            receipe_description= receipe_description,
        )
        return redirect('/receipes')
    
    queryset = Receipe.objects.all()

    if request.GET.get('Search'):
        queryset = queryset.filter(receipe_name__icontains = request.GET.get('Search'))

    context = {'receipes' : queryset}
    return render(request, 'receipes.html', context)



#def delete_receipe(request, id):
    #return redirect('/receipes')

def update_receipe(request, id):
    queryset = Receipe.objects.get(id = id)

    if request.method == "POST":
        data = request.POST
        receipe_image= request.FILES.get('receipe_image')
        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')

        queryset.receipe_name = receipe_name
        queryset.receipe_description = receipe_description

        if receipe_image:
            queryset.receipe_image = receipe_image
        
        queryset.save()
        messages.success(request, "Updated Successfully!")
        return redirect('/receipes/')

    context = {'receipe': queryset}
    return render(request, 'update_receipes.html', context)



def delete_receipe(request, id):
    queryset = Receipe.objects.get(id = id)
    queryset.delete()
   # return HttpResponse("a")
    messages.success(request, "Deleted Successfully!")
    return redirect('/receipes')


def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check if username exists
        if not User.objects.filter(username=username).exists():
            messages.error(request, 'Invalid credintals')
            return redirect('Login_page')

        user = authenticate(username=username, password=password)

        if user is None:
            messages.error(request, 'Invalid Credintals')
            return redirect('Login_page')

        login(request, user)
        messages.success(request, "Logged in successfully")
        return redirect('receipes')

    return render(request, 'Login.html')
def register(request):
    if request.method == "POST":
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Password mismatch
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        # Username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        # Create user
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully. Please login.")
        return redirect("Login_page")

    return render(request, "register.html")

