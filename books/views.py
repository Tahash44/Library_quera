from django.contrib import messages

from django.urls import reverse_lazy, reverse

# Create your views here.
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import CreateView, UpdateView, ListView, DeleteView
from .forms import *
from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from .models import *


class LibraryView(LoginRequiredMixin, ListView):
    model = Library
    context_object_name = "library_list"
    paginate_by = 10

    def get_template_names(self):
        user = self.request.user
        if user.is_admin:
            return "admin/library_list.html"
        return "user/dashboard.html"


def admin_dashboard(request):
    library_id = request.GET.get('library_id')
    selected_library = None
    if library_id:
        try:
            selected_library = Library.objects.get(id=library_id)
        except Library.DoesNotExist:
            selected_library = None

    search = request.GET.get('search', '')
    category_id = request.GET.get('category', '')
    price_min = request.GET.get('price_min')
    price_max = request.GET.get('price_max')
    date_min = request.GET.get('date_min')
    date_max = request.GET.get('date_max')
    favorites = request.GET.get('favorites_only')

    books = Book.objects.all()

    books = Book.objects.all()

    if library_id:
        books = books.filter(library__id=library_id)

    if search:
        books = books.filter(
            Q(title__icontains=search) |
            Q(author__first_name__icontains=search) |
            Q(author__last_name__icontains=search)
        )

    if category_id:
        books = books.filter(category__id=category_id)

    if price_min:
        books = books.filter(price__gte=price_min)
    if price_max:
        books = books.filter(price__lte=price_max)

    if date_min:
        books = books.filter(publish_date__gte=date_min)
    if date_max:
        books = books.filter(publish_date__lte=date_max)
    if favorites:
        books = books.filter(users_favorite_books=request.user)

    books = books.order_by('-id')

    books_paginator = Paginator(books, 10)
    books_page_number = request.GET.get('books_page')
    books_page_obj = books_paginator.get_page(books_page_number)

    authors = Author.objects.all().order_by('-id')
    authors_paginator = Paginator(authors, 10)
    authors_page_number = request.GET.get('authors_page')
    authors_page_obj = authors_paginator.get_page(authors_page_number)

    categories = Category.objects.all().order_by('-id')
    categories_paginator = Paginator(categories, 10)
    categories_page_number = request.GET.get('categories_page')
    categories_page_obj = categories_paginator.get_page(categories_page_number)

    context = {
        'books': books_page_obj,
        'authors': authors_page_obj,
        'categories': categories_page_obj,
        'category_list': Category.objects.all(),
        'search': search,
        'selected_category': category_id,
        'selected_library': selected_library,
        'price_min': price_min,
        'price_max': price_max,
        'date_min': date_min,
        'date_max': date_max,
        'favorites': favorites,
    }
    if request.user.is_admin:
        return render(request, 'admin/dashboard.html', context)
    return render(request, 'user/book_list.html', context)


class BookCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = "admin/admin_form.html"

    def form_valid(self, form):
        library_id = self.request.GET.get("library_id")
        if library_id:
            form.instance.library_id = library_id
        return super().form_valid(form)

    def get_success_url(self):
        library_id = self.request.GET.get("library_id") or self.object.library_id
        return reverse("admin_dashboard") + f"?library_id={library_id}"

    def test_func(self):
        return self.request.user.is_admin


class AuthorCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Author
    form_class = AuthorForm
    template_name = "admin/admin_form.html"

    def test_func(self):
        return self.request.user.is_admin

    def get_success_url(self):
        library_id = self.request.GET.get("library_id")
        if library_id:
            return reverse_lazy("admin_dashboard") + f"?library_id={library_id}"
        return reverse_lazy("admin_dashboard")


class CategoryCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "admin/admin_form.html"

    def test_func(self):
        return self.request.user.is_admin

    def get_success_url(self):
        library_id = self.request.GET.get("library_id")
        if library_id:
            return reverse_lazy("admin_dashboard") + f"?library_id={library_id}"
        return reverse_lazy("admin_dashboard")


class LibraryCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Library
    form_class = LibraryForm
    template_name = "admin/admin_form.html"
    success_url = reverse_lazy("library_list")

    def test_func(self):
        return self.request.user.is_admin

    def get_success_url(self):
        return reverse_lazy("admin_dashboard") + f"?library_id={self.object.id}"


class BookUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = "admin/admin_form.html"

    def test_func(self):
        return self.request.user.is_admin

    def get_success_url(self):
        library_id = self.object.library.id
        return f"{reverse_lazy('admin_dashboard')}?library_id={library_id}"


class AuthorUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Author
    form_class = AuthorForm
    template_name = "admin/admin_form.html"
    success_url = reverse_lazy("admin_dashboard")

    def test_func(self):
        return self.request.user.is_admin

    def get_success_url(self):
        library_id = self.request.GET.get("library_id")
        if library_id:
            return reverse_lazy("admin_dashboard") + f"?library_id={library_id}"
        return reverse_lazy("admin_dashboard")


class CategoryUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = "admin/admin_form.html"
    success_url = reverse_lazy("admin_dashboard")

    def test_func(self):
        return self.request.user.is_admin

    def get_success_url(self):
        library_id = self.request.GET.get("library_id")
        if library_id:
            return reverse_lazy("admin_dashboard") + f"?library_id={library_id}"
        return reverse_lazy("admin_dashboard")


class LibraryUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Library
    form_class = LibraryForm
    template_name = "admin/library_edit.html"
    success_url = reverse_lazy("library_list")

    def test_func(self):
        return self.request.user.is_admin


def delete_book(request, pk):
    library_id = request.GET.get("library_id")
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    messages.success(request, f"کتاب '{book.title}' حذف شد.")
    if library_id:
        return redirect(f"/a/dashboard/?library_id={library_id}")
    return redirect("/a/dashboard/")


@csrf_exempt
def delete_filtered_books_ajax(request):
    if request.method == "POST":
        data = json.loads(request.body)
        library_id = data.get("library_id")
        search = data.get("search", "")
        category_id = data.get("category", "")
        min_price = request.GET.get('min_price')
        max_price = request.GET.get('max_price')
        date_min = request.GET.get("date_min")
        date_max = request.GET.get("date_max")

        books = Book.objects.all()
        if library_id:
            books = books.filter(library__id=library_id)
        if search:
            books = books.filter(
                Q(title__icontains=search) |
                Q(author__first_name__icontains=search) |
                Q(author__last_name__icontains=search)
            )
        if category_id:
            books = books.filter(category__id=category_id)
        if min_price:
            books = books.filter(price__gte=min_price)
        if max_price:
            books = books.filter(price__lte=max_price)
        if date_min:
            books = books.filter(publish_date__gte=date_min)
        if date_max:
            books = books.filter(publish_date__lte=date_max)

        count = books.count()
        books.delete()

        return JsonResponse({"message": f"{count} کتاب حذف شد."})
