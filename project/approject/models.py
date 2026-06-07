# from django.db import models
#
# class HeroImage(models.Model):
#     image = models.ImageField(upload_to='hero/')
#     title = models.CharField(max_length=100, blank=True)
#
#     def __str__(self):
#         return "Главное изображение"
#
# class MenuButton(models.Model):
#     title = models.CharField(max_length=50)
#     link = models.CharField(max_length=200)
#     order = models.IntegerField(default=0)
#
#     class Meta:
#         ordering = ['order']
#
#     def __str__(self):
#         return self.title
#
# class ContentBlock(models.Model):
#     title = models.CharField(max_length=100)
#     text = models.TextField()
#     image = models.ImageField(upload_to='content/')
#     is_active = models.BooleanField(default=True)
#
#     def __str__(self):
#         return self.title