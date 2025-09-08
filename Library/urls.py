"""
URL configuration for Library project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path

import books
from accounts.views import *
from books.views import *
from user_dashboard.views import *

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", login_view, name="login"),
    path("register/", register_view, name="register"),
    path("a/library", LibraryView.as_view(), name="library_list"),
    path("welcome/", welcome, name="welcome"),
    path("a/dashboard/", admin_dashboard, name="admin_dashboard"),
    path("dashboard/book/", admin_dashboard, name="book_list"),
    path("a/add/book", BookCreateView.as_view(), name="book_add"),
    path("a/add/author", AuthorCreateView.as_view(), name="author_add"),
    path("a/add/category", CategoryCreateView.as_view(), name="category_add"),
    path("a/add/library", LibraryCreateView.as_view(), name="library_add"),
    path("a/book/<int:pk>/edit/", BookUpdateView.as_view(), name="book_edit"),
    path("a/author/<int:pk>/edit/", AuthorUpdateView.as_view(), name="author_edit"),
    path("a/category/<int:pk>/edit/", CategoryUpdateView.as_view(), name="category_edit"),
    path("a/library/<int:pk>/edit/", LibraryUpdateView.as_view(), name="library_edit"),

    path('book/<int:pk>/delete/', delete_book, name='delete_book'),
    path('books/delete_filtered_ajax/', delete_filtered_books_ajax, name='delete_filtered_books_ajax'),
    path('dashboard/book/<int:pk>', BookDetailView.as_view(), name='book_detail'),
    path('toggle-favorite/', toggle_favorite_book, name='toggle_favorite_book'),
]
