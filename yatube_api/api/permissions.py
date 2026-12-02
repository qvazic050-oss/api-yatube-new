"""Разрешения доступа к объектам API."""

from rest_framework import permissions


class IsAuthenticatedAuthorOrReadOnly(permissions.IsAuthenticated):
    """Чтение для авторизованных пользователей, изменение для автора."""

    def has_object_permission(self, request, view, publication):
        """Проверить право пользователя на изменение публикации."""
        return (
            request.method in permissions.SAFE_METHODS
            or publication.author == request.user
        )
