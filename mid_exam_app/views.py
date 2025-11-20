from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

# Create your views here.

def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username = username, password = password)

        if user:
            login(request, user)
            return redirect('login_url')
        
        else:
            print("not found")
            return redirect('login_url')
            
        
    return render(request, 'midexam.html')

def sign_up(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            return redirect('signup_url')  


        user = User.objects.create(
            username = username,
            email = email,
            password=password1
        )
        # user.set_password(password1)
        user.save()

    return render(request, 'midexam.html')


def logout_command(request):
    logout(request)
    return redirect('login_url')