from django import forms
from django import forms
from .models import User
from django.contrib.auth.hashers import make_password


class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, label="Username")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")

    is_admin = forms.ChoiceField(
        choices=[("0", "Normal User"), ("1", "Admin")],
        widget=forms.RadioSelect,
        label="User Type",
        initial="0"
    )

    class Meta:
        model = User
        fields = ["username", "email", "first_name", "last_name", "password"]

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")
        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError("Password و Confirm Password مطابقت ندارند")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.password = make_password(self.cleaned_data["password"])
        if self.cleaned_data.get("is_admin") == "1":
            user.is_admin = True
        else:
            user.is_admin = False
        if commit:
            user.save()
        return user
