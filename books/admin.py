from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "category",
        "isbn",
        "published_year",
    )

    search_fields = (
        "title",
        "author",
        "category",
        "isbn",
    )

    list_filter = (
        "category",
        "published_year",
    )

    ordering = ("title",)