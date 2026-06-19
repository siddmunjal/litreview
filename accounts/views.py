from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import CreateView

from reviews.models import Book, Review

from .forms import SignUpForm, UserSearchForm
from .models import UserFollows


class SignUpView(CreateView):
    """Sign-up page. Built on Django's CreateView + UserCreationForm, so
    password hashing and validation are handled by Django itself.
    """

    form_class = SignUpForm
    template_name = 'registration/signup.html'
    success_url = '/'

    def form_valid(self, form):
        response = super().form_valid(form)
        # Log the user in immediately after signing up.
        login(self.request, self.object)
        messages.success(self.request, f'Welcome to LITReview, {self.object.username}!')
        return response


@login_required
def profile(request):
    """The logged-in user's own profile: their books, reviews, and the
    people they follow / are followed by.
    """
    books = Book.objects.filter(created_by=request.user)
    reviews = Review.objects.filter(user=request.user)
    following = User.objects.filter(followed_by__user=request.user)
    followers = User.objects.filter(following__followed_user=request.user)
    return render(request, 'accounts/profile.html', {
        'profile_user': request.user,
        'books': books,
        'reviews': reviews,
        'following': following,
        'followers': followers,
        'is_own_profile': True,
    })


def user_detail(request, username):
    """A public-facing profile page for any user, with a follow/unfollow
    button when viewed by someone else who is logged in.
    """
    profile_user = get_object_or_404(User, username=username)
    books = Book.objects.filter(created_by=profile_user)
    reviews = Review.objects.filter(user=profile_user)
    is_following = False
    if request.user.is_authenticated and request.user != profile_user:
        is_following = UserFollows.objects.filter(
            user=request.user, followed_user=profile_user
        ).exists()
    return render(request, 'accounts/profile.html', {
        'profile_user': profile_user,
        'books': books,
        'reviews': reviews,
        'is_own_profile': request.user == profile_user,
        'is_following': is_following,
    })


@login_required
def follow_user(request, username):
    target = get_object_or_404(User, username=username)
    if target != request.user:
        UserFollows.objects.get_or_create(user=request.user, followed_user=target)
        messages.success(request, f'You are now following {target.username}.')
    return redirect('user-detail', username=username)


@login_required
def unfollow_user(request, username):
    target = get_object_or_404(User, username=username)
    UserFollows.objects.filter(user=request.user, followed_user=target).delete()
    messages.success(request, f'You unfollowed {target.username}.')
    return redirect('user-detail', username=username)


@login_required
def follow_search(request):
    """Search form to find other users to follow, plus the current
    following/followers lists.
    """
    form = UserSearchForm(request.GET or None)
    results = []
    if form.is_bound and form.is_valid():
        query = form.cleaned_data['query']
        results = User.objects.filter(username__icontains=query).exclude(pk=request.user.pk)

    following = User.objects.filter(followed_by__user=request.user)
    followers = User.objects.filter(following__followed_user=request.user)
    following_ids = set(following.values_list('pk', flat=True))

    return render(request, 'accounts/follow_search.html', {
        'form': form,
        'results': results,
        'following': following,
        'followers': followers,
        'following_ids': following_ids,
    })
