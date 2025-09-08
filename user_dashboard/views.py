from django.views import generic
from books.models import Book
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
import json


# Create your views here.

class BookDetailView(generic.DetailView):
    model = Book
    context_object_name = 'book'
    template_name = "user/book_detail.html"


@login_required
def toggle_favorite_book(request):
    if request.method == 'POST' and request.user.is_authenticated:
        data = json.loads(request.body)
        book_id = int(data.get('book_id'))
        book = get_object_or_404(Book, id=book_id)
        user = request.user

        if book in user.favorite_books.all():
            user.favorite_books.remove(book)
            return JsonResponse({'status': 'removed'})
        else:
            user.favorite_books.add(book)
            return JsonResponse({'status': 'added'})

    return JsonResponse({'status': 'error'}, status=400)
