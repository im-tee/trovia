from django.shortcuts import render, redirect
from django.contrib.auth import (
login,
logout,
authenticate
)
from .forms import UserRegisterForm


def register_view(request):

    if request.method == 'POST':

        form = UserRegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect('/')

    else:
        form = UserRegisterForm()

    return render(request, 'register.html', {'form': form})

def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # ROLE BASED REDIRECTS

            if user.role == 'freelancer':
                return redirect('/dashboard/freelancer/')

            elif user.role == 'client':
                return redirect('/dashboard/client/')
            elif user.role == 'recruiter':
                 return redirect('/dashboard/recruiter/')
            elif user.role == 'supplier':
                 return redirect('/dashboard/supplier/')
    return render(request, 'login.html')


def logout_view(request):

    logout(request)

    return redirect('/')