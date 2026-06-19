from django.contrib import admin

from .models import Book, Review


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_by', 'time_created')
    search_fields = ('title', 'author')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('headline', 'book', 'user', 'rating', 'time_created')
    list_filter = ('rating',)
    search_fields = ('headline', 'body')
