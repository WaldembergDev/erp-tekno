from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import UserForm
from .models import User
from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages

# Create your views here.
def login_view(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            login = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=login, password=password)
            if not user:
                # não encontrou o usuário
                messages.error(request, 'Login ou senha inválido')
                return redirect('login_view')
            # encontrou o usuário
            auth_login(request, user)
            messages.success(request, 'Logado com sucesso!')
            return HttpResponse('Você está logado')            
    else:
        form = UserForm()
    context = {
        'form': form
    }
    return render(request, 'users/login.html', context)

