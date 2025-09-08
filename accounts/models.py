from django.contrib.auth.models import AbstractUser
from django.db import models

from books.models import Book


# Create your models here.

class User(AbstractUser):
    is_admin = models.BooleanField(default=False)
    favorite_books = models.ManyToManyField(Book, related_name='users_favorite_books')
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'first_name', 'last_name']
