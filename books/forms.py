from django import forms
from .models import *


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "publish_date", "category", "description", "price"]
        widgets = {
            "publish_date": forms.DateInput(attrs={"type": "date"})
        }


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ["first_name", "last_name", "birthday", "country"]
        widgets = {
            "birthday": forms.DateInput(attrs={"type": "date"})
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]


class LibraryForm(forms.ModelForm):
    class Meta:
        model = Library
        fields = ["name", "location"]
