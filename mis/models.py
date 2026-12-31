from django.db import models
from django.contrib.auth.models import AbstractUser


class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)


class User(AbstractUser):
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=30)
    is_verified = models.BooleanField(default=False)
    token_last_expired = models.DateTimeField(null=True, blank=True)
    token_invalidated_at = models.DateTimeField(null=True, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
