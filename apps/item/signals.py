"""Usuwa plik obrazu powiązany z obiektem Item
 po jego usunięciu lub zmianie."""
from django.db.models.signals import post_delete, pre_save
from django.dispatch import receiver
from .models import Item


@receiver(post_delete, sender=Item)
# pylint: disable=unused-argument
def delete_item_image(sender, instance, **kwargs):
    """
    Usuwa plik z dysku po usunięciu obiektu Item z bazy danych.
    """
    if instance.image and instance.image.name:
        try:
            instance.image.delete(save=False)
        except (FileNotFoundError, PermissionError, OSError) as e:
            print(f"Błąd podczas usuwania pliku: {e}")


@receiver(pre_save, sender=Item)
# pylint: disable=unused-argument
def delete_old_image_on_change(sender, instance, **kwargs):
    """
    Usuwa stare zdjęcie, jeśli użytkownik zmienił je na nowe.
    """
    if not instance.pk:
        return

    try:
        # pylint: disable=no-member
        old_instance = Item.objects.only("image").get(pk=instance.pk)
    except Item.DoesNotExist:
        return

    old_image = old_instance.image
    new_image = instance.image
    # Sprawdzamy czy stare zdjęcie istnieje, czy nazwa jest inna niż nowa

    if (
        old_image and old_image != new_image
            and old_image.name != "profile.png"):
        old_image.delete(save=False)  # type: ignore
