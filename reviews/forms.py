from django import forms

from .models import Book, Review


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'description', 'cover']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class ReviewForm(forms.ModelForm):
    """Review form. `book` and `user` are deliberately excluded — they are
    set by the view from the URL and the logged-in user, never from
    user-submitted form data, so a reviewer can't reassign their review to
    a different book.
    """

    class Meta:
        model = Review
        fields = ['rating', 'headline', 'body']
        widgets = {
            'rating': forms.RadioSelect,
            'body': forms.Textarea(attrs={'rows': 4}),
        }


class BookSearchForm(forms.Form):
    query = forms.CharField(
        label='',
        max_length=255,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Search books by title…'}),
    )
