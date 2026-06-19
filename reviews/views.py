from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import UserFollows

from .forms import BookForm, BookSearchForm, ReviewForm
from .models import Book, Review


def home(request):
    """Homepage. Logged-in users see a feed of reviews from people they
    follow (most recent first). Logged-out users see a public sample of
    recent books to browse, plus a call to sign up.
    """
    if request.user.is_authenticated:
        followed_ids = UserFollows.objects.filter(
            user=request.user
        ).values_list('followed_user_id', flat=True)
        reviews = (
            Review.objects.filter(user_id__in=followed_ids)
            .select_related('book', 'user')
            .order_by('-time_created')
        )
        return render(request, 'reviews/home.html', {
            'reviews': reviews,
            'is_feed': True,
        })

    recent_books = Book.objects.order_by('-time_created')[:9]
    return render(request, 'reviews/home.html', {
        'recent_books': recent_books,
        'is_feed': False,
    })


def book_detail(request, pk):
    """Public book page: anyone (including anonymous users) can view a
    book and its reviews. The "post a review" link only renders for
    logged-in users (handled in the template).
    """
    book = get_object_or_404(Book, pk=pk)
    reviews = book.review_set.select_related('user').all()
    return render(request, 'reviews/book_detail.html', {
        'book': book,
        'reviews': reviews,
    })


@login_required
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.created_by = request.user
            book.save()
            messages.success(request, f'"{book.title}" was added.')
            return redirect('book-detail', pk=book.pk)
    else:
        form = BookForm()
    return render(request, 'reviews/book_form.html', {'form': form})


@login_required
def review_create(request, pk):
    """Create a review for a specific book. The book is taken from the URL
    and the user from the session — neither is exposed as an editable form
    field, so a reviewer cannot reassign the review to a different book.
    """
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            review.save()
            messages.success(request, 'Your review was posted.')
            return redirect('book-detail', pk=book.pk)
    else:
        form = ReviewForm()
    return render(request, 'reviews/review_form.html', {'form': form, 'book': book})


def book_search(request):
    """Book search is open to any visitor, logged in or not."""
    form = BookSearchForm(request.GET or None)
    results = []
    if form.is_bound and form.is_valid():
        query = form.cleaned_data['query']
        results = Book.objects.filter(title__icontains=query)
    return render(request, 'reviews/book_search.html', {'form': form, 'results': results})
