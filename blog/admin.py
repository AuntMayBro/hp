from django.contrib import admin
from .models import Category, Post

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'is_draft', 'created_at')
    list_filter = ('is_draft', 'category', 'author')
    search_fields = ('title', 'summary', 'content')
    raw_id_fields = ('author',)