from django import forms
import django

from .models import Tweet
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ["text", "photo"]


class UserRegistrationForm(UserCreationForm):
    # username = forms.CharField(max_length=150)
    email = forms.EmailField()
    class Meta:
        model = User    
        fields = ["username","email", "password1", "password2"]
    # password = forms.CharField(widget=forms.PasswordInput)