from django import forms
from django.contrib.auth.models import User
from .models import Profile

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'First Name',  'class':"w-full px-4 py-3 rounded-xl border border-gray-300 focus:outline-none focus:ring-2 focus:ring-gray-300"}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last Name', 'class':"w-full px-4 py-3 rounded-xl border border-gray-300 focus:outline-none focus:ring-2 focus:ring-gray-300"}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email','class':"w-full px-4 py-3 rounded-xl border border-gray-300 focus:outline-none focus:ring-2 focus:ring-gray-300"}),
        }



class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'image']
        widgets = {
            'bio': forms.Textarea(attrs={'placeholder': 'Bio', 'class':"w-full px-4 py-3 rounded-xl border border-gray-300 focus:outline-none focus:ring-2 focus:ring-gray-300",}),
            'image': forms.ClearableFileInput(attrs={'class':"w-56 h-10 overflow-hidden border-4 border-gray-300 shadow-md", 'accept' : "image/*", 'onchange': 'previewImage(event)', 'id': 'profileImageInput'}), 
            }