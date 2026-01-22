"""
Docstring for conversation.forms
"""
from django import forms
from .models import ConversationMessage

INPUT_CLASSES = "w-full py-4 px-6 rounded-xl border border-gray-200" \
    " dark:border-gray-700 dark:bg-gray-800 dark:text-white " \
    "focus:outline-none focus:ring-2 focus:ring-indigo-500"


class ConversationMessageForm(forms.ModelForm):
    """ Docstring for ConversationMessageForm
    """
    class Meta:
        """ Docstring for Meta
        """
        model = ConversationMessage
        fields = ("content",)
        widgets = {
            "content": forms.Textarea(
                attrs={
                    "class": INPUT_CLASSES,
                    "placeholder": "Napisz wiadomość do ......",
                    "rows": 4,
                }
            )
        }
