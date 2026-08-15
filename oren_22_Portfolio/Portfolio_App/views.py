from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import ContactForm, LoginForm, RegistrationForm
from .models import *



def home(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    experiences = Experience.objects.all().order_by('-start_date')
    education = Education.objects.all().order_by('-start_date')

    context = {
        'profile': profile,
        'skills': skills,
        'projects': projects,
        'experiences': experiences,
        'education': education,
    }

    return render(request, 'Portfolio/home.html', context)


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Registration successful. You can now log in.'
            )
            return redirect('login')
    else:
        form = RegistrationForm()

    return render(
        request,
        'Portfolio/register.html',
        {'form': form}
    )


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            username_or_email = form.cleaned_data['username_or_email']
            password = form.cleaned_data['password']

            user = authenticate(
                request,
                username=username_or_email,
                password=password
            )

            # If username authentication fails, try email.
            if user is None:
                try:
                    matching_user = User.objects.get(
                        email__iexact=username_or_email
                    )

                    user = authenticate(
                        request,
                        username=matching_user.username,
                        password=password
                    )
                except User.DoesNotExist:
                    user = None

            if user is not None:
                login(request, user)
                return redirect('dashboard')

            form.add_error(
                None,
                'Invalid username/email or password.'
            )
    else:
        form = LoginForm()

    return render(
        request,
        'Portfolio/login.html',
        {'form': form}
    )


def logout_view(request):
    logout(request)
    return redirect('home')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your message has been sent successfully!'
            )
            return redirect('contact')
    else:
        form = ContactForm()

    return render(
        request,
        'Portfolio/contact.html',
        {'form': form}
    )


def cv(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    experiences = Experience.objects.all().order_by('-start_date')
    education = Education.objects.all().order_by('-start_date')
    projects = Project.objects.all()

    context = {
        'profile': profile,
        'skills': skills,
        'experiences': experiences,
        'education': education,
        'projects': projects,
    }

    return render(request, 'Portfolio/cv.html', context)


@login_required
def dashboard(request):
    profile = Profile.objects.first()

    context = {
        'profile': profile,
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'experiences': Experience.objects.all(),
        'education': Education.objects.all(),
    }

    return render(
        request,
        'Portfolio/dashboard.html',
        context
    )