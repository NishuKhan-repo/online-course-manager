from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django import forms
# from django.forms import Signup_form
from users.models import CustomUser

# Create your views here.
class Signup_form(forms.ModelForm):
    email = forms.EmailField(label='Email Address')
    password1 = forms.CharField(widget=forms.PasswordInput, label='Password')
    password2 = forms.CharField(widget=forms.PasswordInput, label='Re-enter Password')
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'role'] # 'password1', 'password2',

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('password1') != cleaned_data.get('password2'):
            raise forms.ValidationError("Passwords do not match")
        return cleaned_data

def signup_view(request):
    if request.method == 'POST':
        form = Signup_form(request.POST)
        if form.is_valid():
            user = CustomUser.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                role=form.cleaned_data['role'],
                password=form.cleaned_data['password1'],
            )
            login(request, user)
            return redirect('home')  # ✅ success
    else:
        form = Signup_form()  # fresh form for GET requests

    # ✅ always return render for both GET and invalid POST
    return render(request, 'register.html', {'form': form})
        
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data = request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username = username, password = password)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def profile_view(request):
    if request.user.is_authenticated:
        return render(request, 'accounts/profile.html', {'user': request.user})
    else:
        return redirect('login')

def logout_view(request):
    logout(request)
    return redirect('login')

