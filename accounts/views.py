from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .models import User

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
     
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                phone=phone,
                address=address
            )
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('home')
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return render(request, 'main/auth/register.html')
    
    return render(request, 'main/auth/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password!")
    
    return render(request, 'main/auth/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect('home')