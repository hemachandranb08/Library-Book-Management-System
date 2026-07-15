from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm


# Display all books
def home(request):
    query = request.GET.get("q")

    if query:
        books = Book.objects.filter(title__icontains=query)
    else:
        books = Book.objects.all()

    context = {
        "books": books,
        "query": query,
    }

    return render(request, "books/home.html", context)


# Add Book
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("home")

    else:
        form = BookForm()

    return render(request, "books/add_book.html", {"form": form})


# Delete Book
def delete_book(request, pk):
    book = get_object_or_404(Book, id=pk)

    if request.method == "POST":
        book.delete()
        return redirect("home")

    return render(request, "books/delete_book.html", {"book": book})