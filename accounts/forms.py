from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class SignUpForm(UserCreationForm):
    """Sign-up form built on Django's built-in UserCreationForm.

    We just add an email field on top of the default username/password
    fields that Django already validates and hashes for us.
    """

    email = forms.EmailField(required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class UserSearchForm(forms.Form):
    query = forms.CharField(
        label='',
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Search users by name…'}),
    )
