"""Configuration for the item app."""
from django.apps import AppConfig


class ItemConfig(AppConfig):
    """
    Docstring for ItemConfig
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'item'

    def ready(self):
        # Importujemy sygnały tutaj, aby uniknąć problemów z importami kołowymi
        # pylint: disable=import-outside-toplevel
        # pylint: disable=unused-import
        import item.signals  # type: ignore[reportUnusedImports] # noqa: F401
