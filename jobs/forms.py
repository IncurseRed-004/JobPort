from django import forms
from django.contrib.auth.models import User
from .models import Job, Application

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ('username', 'email', 'password')

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ('title', 'company', 'location', 'description', 'salary')

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ('message',)