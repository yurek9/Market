""" Docstring for conversation.admin
"""
from django.contrib import admin
from .models import Conversation, ConversationMessage


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    """ Docstring for ConversationAdmin  """
    list_display = ("item", "display_members", "created_at", "modified_at")
    list_filter = ("created_at", "modified_at", "item")
    search_fields = ("item__name", "members__username")
    readonly_fields = ("created_at", "modified_at")

    def display_members(self, obj):
        """  Wyświetla nazwy użytkowników w liście rozmów """
        return ", ".join([user.username for user in obj.members.all()])

    display_members.short_description = "Uczestnicy"


@admin.register(ConversationMessage)
class ConversationMessageAdmin(admin.ModelAdmin):
    """ Docstring for ConversationMessageAdmin  """
    list_display = (
        "conversation", "created_by", "created_at", "short_content")
    list_filter = ("created_at", "created_by")
    search_fields = ("content", "created_by__username")
    readonly_fields = ("created_at",)

    def short_content(self, obj):
        """ Skraca treść wiadomości w podglądzie listy """
        return (
            obj.content[:50] + "..." if len(obj.content) > 50 else obj.content)

    short_content.short_description = "Treść"
