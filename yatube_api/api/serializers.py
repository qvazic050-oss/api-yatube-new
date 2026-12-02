"""Сериализаторы моделей приложения публикаций."""

from rest_framework import serializers

from posts.models import Comment, Group, Post


class AuthorSerializer(serializers.ModelSerializer):
    """Базовый сериализатор объектов с автором."""

    author = serializers.SlugRelatedField(
        slug_field='username',
        read_only=True,
    )


class PostSerializer(AuthorSerializer):
    """Сериализатор публикаций."""

    class Meta:
        model = Post
        fields = '__all__'


class GroupSerializer(serializers.ModelSerializer):
    """Сериализатор групп публикаций."""

    class Meta:
        model = Group
        fields = '__all__'


class CommentSerializer(AuthorSerializer):
    """Сериализатор комментариев."""

    class Meta:
        model = Comment
        fields = '__all__'
        read_only_fields = ('post',)
