"""Conversation (jako "pokój" rozmów powiązany z konkretnym przedmiotem)
oraz ConversationMessage (pojedyncze wiadomości).
"""
from django.contrib.auth import get_user_model
from django.db import models
from item.models import Item  # Importujemy model przedmiotu
User = get_user_model()


class Conversation(models.Model):
    """ Conversation  pokój rozmów powiązany z konkretnym przedmiotem
    """
    item = models.ForeignKey(
        Item, related_name='conversations', on_delete=models.CASCADE)
    members = models.ManyToManyField(User, related_name='conversations')
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        """Sortowanie: ordering = ('-modified_at',) sprawia, że najnowsze rozmowy są na górze
        """
        ordering = ('-modified_at',)

    def __str__(self):
        return f"Conversation for {self.item} ({self.pk})"


class ConversationMessage(models.Model):
    """ ConversationMessage  pojedyncza wiadomość w rozmowie.
    """
    conversation = models.ForeignKey(
        Conversation, related_name='messages', on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        User, related_name='created_messages', on_delete=models.CASCADE)
    is_read = models.BooleanField(default=False)

    class Meta:
        """Indeksowanie: Indeks na conversation i created_at
            poprawia wydajność przy pobieraniu wiadomości.
        """
        ordering = ('created_at',)
        indexes = [
            models.Index(fields=["conversation", "created_at"]),
            # models.Index(fields=["conversation", "is_read", "created_by"]),
        ]

    def __str__(self):
        return f"Message by {self.created_by} at {self.created_at}"
