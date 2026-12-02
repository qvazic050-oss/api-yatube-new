"""Наборы представлений для работы с объектами API."""

from django.shortcuts import get_object_or_404
from rest_framework import viewsets

from posts.models import Group, Post

from .permissions import IsAuthenticatedAuthorOrReadOnly
from .serializers import CommentSerializer, GroupSerializer, PostSerializer


class AuthorViewSet(viewsets.ModelViewSet):
    """Базовый набор представлений для объектов с автором."""

    permission_classes = (IsAuthenticatedAuthorOrReadOnly,)

    def perform_create(self, serializer):
        """Сохранить объект с указанием автора."""
        serializer.save(author=self.request.user)


class PostViewSet(AuthorViewSet):
    """Управление публикациями."""

    queryset = Post.objects.select_related('author', 'group')
    serializer_class = PostSerializer


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """Предоставление доступа к группам публикаций."""

    queryset = Group.objects.all()
    serializer_class = GroupSerializer


class CommentViewSet(AuthorViewSet):
    """Управление комментариями к публикациям."""

    serializer_class = CommentSerializer

    def get_post(self):
        """Получить публикацию по идентификатору из URL."""
        return get_object_or_404(
            Post,
            pk=self.kwargs.get('post_id'),
        )

    def get_queryset(self):
        """Получить комментарии к выбранной публикации."""
        return self.get_post().comments.select_related('author')

    def perform_create(self, serializer):
        """Сохранить комментарий с указанием автора и публикации."""
        serializer.save(
            author=self.request.user,
            post=self.get_post(),
        )
