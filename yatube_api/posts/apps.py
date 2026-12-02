"""Конфигурация приложения публикаций."""

from django.apps import AppConfig


class PostsConfig(AppConfig):
    """Настройки приложения публикаций."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'posts'
    verbose_name = 'Публикации'
