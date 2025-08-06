from django.shortcuts import render
from .models import Book, Category, Author

def home(request):
    books = Book.objects.all()
    return render(request, 'store/home.html', {'books': books})

def author_books(request, author_id):
    author = Author.objects.get(id=author_id)
    return render(request, 'store/author_books.html', {'author': author})

def category_books(request, category_id):
    category = Category.objects.get(id=category_id)
    return render(request, 'store/category_books.html', {'category': category})
