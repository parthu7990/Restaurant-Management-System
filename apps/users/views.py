from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        phone = request.POST.get('phone', '')
        
        if password1 != password2:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'users/signup.html')
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken!')
            return render(request, 'users/signup.html')
        if len(password1) < 6:
            messages.error(request, 'Password must be at least 6 characters!')
            return render(request, 'users/signup.html')
        
        user = CustomUser.objects.create_user(
            username=username, email=email, password=password1,
            first_name=first_name, last_name=last_name, phone=phone
        )
        login(request, user)
        messages.success(request, f'Welcome {first_name or username}! Account created successfully.')
        return redirect('home')
    return render(request, 'users/signup.html')

def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        messages.error(request, 'Invalid username or password!')
    return render(request, 'users/login.html')

def user_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')

@login_required
def profile(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.email = request.POST.get('email', user.email)
        user.phone = request.POST.get('phone', user.phone)
        user.address = request.POST.get('address', user.address)
        user.save()
        messages.success(request, 'Profile updated successfully!')
    from apps.orders.models import Order
    orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]
    return render(request, 'users/profile.html', {'orders': orders})
