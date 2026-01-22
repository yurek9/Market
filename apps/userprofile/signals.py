"""
Docstring for userprofile.signals
"""
import os
from django.db.models.signals import post_save, post_delete, pre_save
from django.conf import settings
from django.dispatch import receiver
from .models import Profile


# 1. Automatyczne tworzenie profilu przy rejestracji
# pylint: disable=unused-argument
@receiver(
    post_save,
    sender=settings.AUTH_USER_MODEL
)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Docstring for create_user_profile
    """
    if created:
        # pylint: disable=no-member
        Profile.objects.create(user=instance)


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def save_user_profile(sender, instance, **kwargs):
    """
    Docstring for save_user_profile
    """
    # Używamy hasattr, aby sprawdzić czy profil istnieje przed zapisem
    if hasattr(instance, "profile"):
        instance.profile.save()
    else:
        Profile.objects.create(user=instance)  # pylint: disable=no-member


# 2. Usuwanie awatara z dysku po usunięciu profilu/użytkownika
@receiver(post_delete, sender=Profile)
def delete_avatar_on_delete(sender, instance, **kwargs):
    """
    Docstring for delete_avatar_on_delete

    :param sender: Description
    :param instance: Description
    :param kwargs: Description
    """
    if instance.avatar:
        if os.path.isfile(instance.avatar.path):
            os.remove(instance.avatar.path)


# 3. Usuwanie STAREGO awatara z dysku podczas wgrywania NOWEGO
@receiver(pre_save, sender=Profile)
def delete_old_avatar_on_change(sender, instance, **kwargs):
    """
    Docstring for delete_old_avatar_on_change

    :param sender: Description
    :param instance: Description
    :param kwargs: Description
    """
    if not instance.pk:
        return False

    try:
        # pylint: disable=no-member
        old_avatar = Profile.objects.get(pk=instance.pk).avatar
    except Profile.DoesNotExist:
        return False

    new_avatar = instance.avatar
    if (old_avatar and old_avatar != new_avatar and old_avatar.name != "avatars/profile.png"):
        if os.path.isfile(old_avatar.path):
            os.remove(old_avatar.path)
