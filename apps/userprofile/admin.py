"""
Docstring for userprofile.admin
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth import get_user_model

from .models import Profile


# Definiujemy styl wyświetlania profilu wewnątrz edycji użytkownika
class ProfileInline(admin.StackedInline):
    """
    Docstring for ProfileInline
    """
    model = Profile
    can_delete = False
    verbose_name_plural = "Profile"
    # Opcjonalnie: określ, które pola mają być widoczne
    fields = ("phone_number", "location", "avatar", "bio")


# Tworzymy nową definicję UserAdmin, która zawiera nasz profil
class UserAdmin(BaseUserAdmin):
    """
    Docstring for UserAdmin
    """
    inlines = (ProfileInline,)

    # Dodajemy kolumny w widoku listy użytkowników dla lepszej przejrzystości
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "is_staff",
        "get_location",
    )

    def get_location(self, instance):
        """
        Pobiera lokalizację z powiązanego profilu użytkownika.
        """
        try:
            return instance.profile.location
        except Profile.DoesNotExist:
            return "Brak lokalizacji"

    get_location.short_description = "Lokalizacja"


User = get_user_model()
# Najpierw wyrejestrowujemy domyślny model User,
#  a potem rejestrujemy naszą wersję
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


# Rejestrujemy też Profile osobno,
# jeśli chciałbyś mieć do nich szybki dostęp (opcjonalnie)
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    """
    Docstring for ProfileAdmin
    """
    list_display = ("user", "phone_number", "location")
    search_fields = ("user__username", "phone_number", "location")
