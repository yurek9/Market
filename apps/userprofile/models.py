"""
Docstring for userprofile.models
"""
from django.contrib.auth import get_user_model
from django.db import models
User = get_user_model()


class Profile(models.Model):
    """
    Docstring for Profile
    """
    # Relacja 1-do-1 z modelem User
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="profile"
    )

    # Dodatkowe pola
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    avatar = models.ImageField(
        upload_to="avatars",
        blank=True, null=True, default="avatars/profile.png")
    bio = models.TextField(max_length=500, blank=True)

    class Meta:
        """
        Docstring for Meta
        """
        verbose_name = "Profil użytkownika"
        verbose_name_plural = "Profile użytkowników"

    def __str__(self):
        # noqa: F401 # type: ignore # pylint: disable=no-member
        return f"Profil użytkownika {self.user.username}"
