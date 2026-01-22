"""
Docstring for apps.userprofile.forms
"""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import Profile

# Wspólne klasy dla spójnego wyglądu
INPUT_CLASSES = "w-full py-4 px-6 rounded-xl border border-gray-200" \
    "dark:border-gray-700 dark:bg-gray-800 dark:text-white " \
    "focus:outline-none focus:ring-2 focus:ring-indigo-500 transition-all"

# pylint: disable=too-many-ancestors

# pylint: disable=too-few-public-methods
User = get_user_model()


class SignupForm(UserCreationForm):
    """Formularz rejestracji użytkownika
    z dodatkowymi polami i stylami Tailwind."""
    class Meta:
        """# Tutaj wymieniamy TYLKO pola z modelu User.
        # Hasła zostaną dodane automatycznie przez UserCreationForm."""
        model = User
        fields = ("username", "email")
        widgets = {
            "username": forms.TextInput(
                attrs={"class": INPUT_CLASSES,
                       "placeholder": "Twoja nazwa użytkownika"}
            ),
            "email": forms.EmailInput(
                attrs={"class": INPUT_CLASSES,
                       "placeholder": "Twój adres e-mail"}
            ),
        }

    # Nadpisujemy pola haseł, aby dodać im klasy Tailwinda
    def __init__(self, *args, **kwargs):
        super(SignupForm, self).__init__(*args, **kwargs)
        # Iterujemy po wszystkich polach, aby nadać im ten sam styl
        for field_name in self.fields:
            self.fields[field_name].widget.attrs["class"] = INPUT_CLASSES
            # Opcjonalnie dodajemy placeholder dla haseł
            if "password" in field_name:
                self.fields[field_name].widget.attrs["placeholder"] = "********"


class EditProfileForm(forms.ModelForm):
    """
    Docstring for EditProfileForm
    """
    class Meta:
        """
        Formularz do edycji dodatkowych danych w modelu Profile.
        """
        model = Profile
        fields = ("phone_number", "location", "avatar", "bio")
        widgets = {
            "phone_number": forms.TextInput(
                attrs={"class": INPUT_CLASSES,
                       "placeholder": "Twój numer telefonu"}
            ),
            "location": forms.TextInput(
                attrs={"class": INPUT_CLASSES,
                       "placeholder": "Twoja lokalizacja"}
            ),
            "avatar": forms.FileInput(attrs={"class": INPUT_CLASSES}),
            "bio": forms.Textarea(
                attrs={
                    "class": INPUT_CLASSES,
                    "rows": 4,
                    "placeholder": "Napisz coś o sobie...",
                }
            ),
        }


class EditUserForm(forms.ModelForm):
    """
    Opcjonalny formularz do zmiany podstawowych danych
    (imię, nazwisko) w modelu User.
    """

    class Meta:
        """
        Docstring for Meta
        """
        model = User
        fields = ("first_name", "last_name", "email")
        widgets = {
            "first_name": forms.TextInput(attrs={"class": INPUT_CLASSES}),
            "last_name": forms.TextInput(attrs={"class": INPUT_CLASSES}),
            "email": forms.EmailInput(attrs={"class": INPUT_CLASSES}),
        }
