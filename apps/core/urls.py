"""
Docstring for core.urls
"""
from django.urls import path
from . import views
# Importuje widoki z tego samego folderu (apps/core/views.py)
# pylint: disable=invalid-name
app_name = "core"

urlpatterns = [
    # Upewnij się, że nazwa zmiennej to 'urlpatterns'
    #  (małe litery, liczba mnoga)
    path("", views.index, name="index"),
    path("contact/", views.contact, name="contact"),
    path("about/", views.about, name="about"),
]
