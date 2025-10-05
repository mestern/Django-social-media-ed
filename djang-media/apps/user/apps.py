from django.apps import AppConfig
from apps import user


class UserConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = user.__name__
    verbose_name = 'User'
    verbose_name_plural = 'Users'
