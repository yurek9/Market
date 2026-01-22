"""
Docstring for item.urls
"""
from django.urls import path
from . import views
# pylint: disable=invalid-name
app_name = "item"  # Namespace dla aplikacji 'item'

urlpatterns = [
    # Ścieżka do listy wszystkich przedmiotów (np. wyszukiwarka)
    path("", views.items, name="items"),
    # Ścieżka do dodawania nowego przedmiotu
    path("new/", views.new, name="new"),
    # Ścieżka do szczegółów przedmiotu (używamy klucza głównego pk)
    path("<int:pk>/", views.detail, name="detail"),
    # Ścieżki do usuwania i edycji
    path("<int:pk>/delete/", views.delete, name="delete"),
    path("<int:pk>/edit/", views.edit, name="edit"),
]
