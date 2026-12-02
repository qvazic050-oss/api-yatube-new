"""Модели публикаций, групп и комментариев."""

from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class AuthorContent(models.Model):
    """Абстрактная модель текстового контента с автором."""

    text = models.TextField('Текст')
    author = models.ForeignKey(
        User,
        verbose_name='Автор',
        on_delete=models.CASCADE,
        related_name='%(class)ss',
    )

    class Meta:
        abstract = True


class Group(models.Model):
    """Группа публикаций."""

    title = models.CharField('Название', max_length=200)
    slug = models.SlugField('Идентификатор', unique=True)
    description = models.TextField('Описание')

    class Meta:
        verbose_name = 'Группа'
        verbose_name_plural = 'Группы'

    def __str__(self):
        """Вернуть название группы."""
        return self.title


class Post(AuthorContent):
    """Публикация пользователя."""

    pub_date = models.DateTimeField(
        'Дата публикации',
        auto_now_add=True,
    )
    image = models.ImageField(
        'Изображение',
        upload_to='posts/',
        null=True,
        blank=True,
    )
    group = models.ForeignKey(
        Group,
        verbose_name='Группа',
        on_delete=models.SET_NULL,
        related_name='posts',
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = 'Публикация'
        verbose_name_plural = 'Публикации'

    def __str__(self):
        """Вернуть текст публикации."""
        return self.text


class Comment(AuthorContent):
    """Комментарий к публикации."""

    post = models.ForeignKey(
        Post,
        verbose_name='Публикация',
        on_delete=models.CASCADE,
        related_name='comments',
    )
    created = models.DateTimeField(
        'Дата добавления',
        auto_now_add=True,
        db_index=True,
    )

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
