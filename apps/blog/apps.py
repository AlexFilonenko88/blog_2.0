from django.apps import AppConfig
from django.contrib import admin

from .models import Post


class BlogConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.blog"
    verbose_name = "Блог"
    admin.site.register(Post)
