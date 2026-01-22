"""
Docstring for apps.item.forms
"""
from django import forms
from .models import Item

# Wspólne klasy dla pól formularza
INPUT_CLASSES = "w-full py-4 px-6 rounded-xl border border-gray-200" \
    "dark:border-gray-700 dark:bg-gray-800 " \
    "dark:text-white focus:outline-none focus:ring-2 " \
    "focus:ring-indigo-500 transition-all"


class NewItemForm(forms.ModelForm):
    """Docstring for NewItemForm"""
    class Meta:
        """Docstring for Meta"""
        model = Item
        fields = (
            "category",
            "name",
            "description",
            "price",
            "image",
        )
        widgets = {
            "category": forms.Select(attrs={"class": INPUT_CLASSES}),
            "name": forms.TextInput(
                attrs={"class": INPUT_CLASSES,
                       "placeholder": "Nazwa przedmiotu..."}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": INPUT_CLASSES,
                    "placeholder": "Opisz swój przedmiot...",
                    "rows": 4,
                }
            ),
            "price": forms.TextInput(
                attrs={"class": INPUT_CLASSES, "placeholder": "Cena w zł..."}
            ),
            "image": forms.FileInput(attrs={"class": INPUT_CLASSES}),
        }


class EditItemForm(forms.ModelForm):
    """Docstring for EditItemForm"""
    class Meta:
        """Docstring for Meta"""
        model = Item
        fields = (
            "name",
            "description",
            "price",
            "image",
            "is_sold",
        )
        widgets = {
            "name": forms.TextInput(
                attrs={"class": INPUT_CLASSES,
                       "placeholder": "Nazwa przedmiotu..."}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": INPUT_CLASSES,
                    "placeholder": "Opisz swój przedmiot...",
                    "rows": 4,
                }
            ),
            "price": forms.TextInput(
                attrs={"class": INPUT_CLASSES, "placeholder": "Cena w zł..."}
            ),
            "image": forms.FileInput(attrs={"class": INPUT_CLASSES}),
            "is_sold": forms.CheckboxInput(
                attrs={"class": "h-6 w-6 rounded border-gray-300"
                       "text-indigo-600 focus:ring-indigo-500"}
            ),
        }
