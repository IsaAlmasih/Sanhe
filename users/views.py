from django.shortcuts import render

from forms import RegisterForm
from .models import User
from django.contrib import messages
from django.contrib.auth.hashers import make_password

from django.shortcuts import render, redirect

# Create your views here.


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.password = form.cleaned_data['password']
            user.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = User.objects.get(email=email)
            if user.password == password:
                request.session['user_id'] = user.id
                return redirect('profile')
            else:
                messages.error(request, "Неверный пароль")
        except User.DoesNotExist:
            messages.error(request, "Пользователь не найден")
    return render(request, 'login.html')


def profile_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = User.objects.get(id=user_id)
    return render(request, 'profile.html', {'user': user})


def logout_view(request):
    request.session.flush()
    return redirect('login')
