"""
Docstring for item.admin
"""
from django.contrib import admin
from .models import Category, Item


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    Docstring for CategoryAdmin
    """
    list_display = ("name",)


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    """
    Docstring for ItemAdmin
    """
    list_display = ("name", "category", "price", "is_sold", "created_by")
    list_filter = ("category", "is_sold", "created_at")
    search_fields = ("name", "description")
