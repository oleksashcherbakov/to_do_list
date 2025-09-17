from django.db import models
from packaging.tags import Tag


class Task(models.Model):
    content = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    is_done = models.BooleanField(default=False)
    tags = models.ManyToManyField("Tag")


class Tag(models.Model):
    name = models.CharField(max_length=50)

