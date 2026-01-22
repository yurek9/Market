"""
Docstring for conversation.urls
"""
from django.urls import path
from . import views

# pylint: disable=invalid-name
app_name = "conversation"

urlpatterns = [
    path("", views.inbox, name="inbox"),
    path("new/<int:item_pk>/", views.new_conversation, name="new"),
    path("<int:pk>/", views.detail, name="detail"),
]
