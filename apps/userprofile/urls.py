"""
Docstring for userprofile.urls
"""
from django.urls import path
from . import views

# pylint: disable=invalid-name
app_name = "userprofile"

urlpatterns = [
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("profile/<str:username>/", views.profile, name="profile"),

]
