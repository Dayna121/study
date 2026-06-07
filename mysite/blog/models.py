from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse
class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=Post.Status.PUBLISHED)

class Post(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'ЧР', 'Черновик'
        PUBLISHED = 'ОБ', 'Опубликован'

    title = models.CharField(verbose_name='Заголовок',max_length=250)
    slug = models.SlugField(verbose_name='Метка (slug)',
                            max_length=250,
                            unique_for_date='publish')
    author = models.ForeignKey(User,
                               verbose_name='Автор',
                               on_delete=models.CASCADE,
                               related_name='blog_posts')
    body = models.TextField(verbose_name='Текст поста')
    publish = models.DateTimeField(verbose_name='Опубликовать',default=timezone.now)
    created = models.DateTimeField(verbose_name='Создан',auto_now_add=True)
    updated = models.DateTimeField(verbose_name='Обновлен',auto_now=True)
    status = models.CharField(verbose_name='Статус',
                              max_length=2,
                              choices=Status.choices,
                              default=Status.DRAFT)
    objects = models.Manager()
    published = PublishedManager()

    class Meta:
        verbose_name ='Пост'
        verbose_name_plural = 'Посты'
        ordering = ['-publish']
        indexes = [models.Index(fields=['-publish'])]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:post_detail', args=[self.publish.day,
                                                 self.publish.month,
                                                 self.publish.year,
                                                 self.slug])
