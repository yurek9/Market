"""
Docstring for item.models
"""
from io import BytesIO  # Do obsługi danych w pamięci
from PIL import Image  # <--- TEGO BRAKUJE (z biblioteki Pillow)
from django.core.files import File  # Do zapisu przetworzonego pliku
from django.contrib.auth import get_user_model
from django.db import models
User = get_user_model()


class Category(models.Model):
    """
    Docstring for Category
    """
    name = models.CharField(max_length=255)

    class Meta:
        """
        Docstring for Meta
        """
        ordering = ("name",)
        verbose_name_plural = "Categories"

    def __str__(self):
        """__str__ returns <type 'str'>"""
        return str(self.name)


class Item(models.Model):
    """
    Docstring for Item
    """
    category = models.ForeignKey(
        Category, related_name="items", on_delete=models.CASCADE
    )
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    # Zdjęcia trafią do /media/item_images/
    image = models.ImageField(upload_to="item_images", blank=True, null=True)
    is_sold = models.BooleanField(default=False)
    # Relacja do użytkownika, który wystawił przedmiot
    created_by = models.ForeignKey(
        User, related_name="items", on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        """
        Docstring for Meta
        """
        ordering = ("-created_at",)

    def __str__(self):
        """Return the item name as string representation"""
        return str(self.name)

    def save(self, *args, **kwargs):
        # Jeśli dodano nowe zdjęcie
        if self.image:
            img = Image.open(self.image)

            # Jeśli zdjęcie jest większe niż 800px, zmniejszamy je
            if img.height > 800 or img.width > 800:
                output_size = (800, 800)
                img.thumbnail(output_size)

                # Zapisujemy przetworzone zdjęcie z powrotem do pola image
                output = BytesIO()
                img.save(
                    output, format="JPEG", quality=70
                )  # Kompresja na 70% dla oszczędności miejsca
                output.seek(0)

                self.image = File(output, name=self.image.name)

        super().save(*args, **kwargs)
