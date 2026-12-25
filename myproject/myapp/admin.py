from django.contrib import admin




from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('isbn', 'title', 'author', 'category', 'price', 'isavailable')
    search_fields = ('isbn', 'title', 'author', 'category')
