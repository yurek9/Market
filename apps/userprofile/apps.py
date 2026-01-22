"""Konfiguracja aplikacji userprofile."""

from django.apps import AppConfig


class UserprofileConfig(AppConfig):
    """Konfiguracja aplikacji userprofile."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'userprofile'

    def ready(self):
        # Importujemy sygnały tutaj, aby uniknąć problemów z importami kołowymi

        # pylint: disable=import-outside-toplevel
        # pylint: disable=unused-import # noqa: F401
        # type: ignore[reportUnusedImports]
        # pylint: disable=import-outside-toplevel
        # type: ignore[reportUnusedImports]
        import userprofile.signals  # noqa: F401 # type: ignore
