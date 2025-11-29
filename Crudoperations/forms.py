from django import forms
from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from Crudoperations.models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'age', 'course', 'phone_number', 'email']


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    # Ensure email is saved
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data.get("email")

        if commit:
            user.save()
        return user
