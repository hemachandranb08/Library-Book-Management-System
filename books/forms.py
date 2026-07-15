from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'category',
            'isbn',
            'publisher',
            'published_year',
            'description',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Book Title'
            }),

            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Author Name'
            }),

            'category': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Category'
            }),

            'isbn': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter ISBN Number'
            }),

            'publisher': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Publisher'
            }),

            'published_year': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Published Year'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Book Description'
            }),
        }