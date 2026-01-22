"""
Docstring for dashboard.urls
"""
from django.urls import path
from . import views

# pylint: disable=invalid-name
app_name = "dashboard"

urlpatterns = [
    path("", views.index, name="index"),
]
