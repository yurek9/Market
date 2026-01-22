"""
Docstring for apps.userprofile.views
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from item.models import Item
from .models import Profile
from .forms import SignupForm, EditProfileForm, EditUserForm
User = get_user_model()
# dynamicznie zwraca klasę modelu użytkownika, nawet jeśli została nadpisana w AUTH_USER_MODEL.
# Teraz możesz bezpiecznie używać 'User'


def signup(request):
    """ Logika obsługi formularza rejestracji użytkownika """
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = SignupForm()
    return render(
        request,
        "userprofile/signup.html",
        {
            "form": form,
            "title": "Rejestracja"
        }
    )


def profile(request, username):
    """
    # Pobieramy użytkownika na podstawie username z adresu URL
    """
    user_instance = get_object_or_404(User, username=username)
    # Pobieramy wszystkie przedmioty tego użytkownika, które nie są sprzedane
    items = Item.objects.filter(  # pylint: disable=E1101
        created_by=user_instance, is_sold=False
    ).order_by("-created_at")
    return render(
        request,
        "userprofile/profile.html",
        {
            "user_profile": user_instance,
            "items": items,
        },
    )


@login_required
def edit_profile(request):
    """ Zmieniamy nazwę zmiennej z 'profile' na 'user_profile'"""
    # pylint: disable=no-member
    user_profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        user_form = EditUserForm(request.POST, instance=request.user)
        # Tu również zmieniamy na 'user_profile'
        profile_form = EditProfileForm(
            request.POST, request.FILES, instance=user_profile
        )

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(
                request, "Twój profil został pomyślnie zaktualizowany!")
            return redirect(
                "userprofile:profile", username=request.user.username)
        else:
            messages.error(request, "Proszę poprawić błędy w formularzu.")
    else:
        user_form = EditUserForm(instance=request.user)
        # I tutaj zmiana
        profile_form = EditProfileForm(instance=user_profile)

    return render(
        request,
        "userprofile/edit_profile.html",
        {
            "user_form": user_form,
            "profile_form": profile_form,
            "title": "Ustawienia profilu",
        },
    )
