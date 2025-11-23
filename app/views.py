from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.core.mail import send_mail
from django.contrib import messages
from django.contrib.auth.models import User


def home(request):
    return render(request, 'app/home.html')

def student_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, 'Registration successful! You can now log in.')
            return redirect('student_login')
    return render(request, 'app/register.html')


def student_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Adminga email jo'natish
            send_mail(
                'Student Logged In',
                f'{user.username} logged in.',
                'from@example.com',  # default_from_email ishlaydi ham
                ['rahimovshohjahon69@gmail.com'],
                fail_silently=False,
            )
            messages.success(request, 'Login successful!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'app/login.html')


def student_logout(request):
    username = request.user.username
    logout(request)
    # Adminga email jo'natish
    send_mail(
        'Student Logged Out',
        f'{username} logged out.',
        'from@example.com',
        ['rahimovshohjahon69@gmail.com'],
        fail_silently=False,
    )
    messages.success(request, 'You have been logged out.')
    return redirect('home')
