from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('books/search/', views.book_search, name='book-search'),
    path('books/new/', views.book_create, name='book-create'),
    path('books/<int:pk>/', views.book_detail, name='book-detail'),
    path('books/<int:pk>/review/new/', views.review_create, name='review-create'),
]
