from django.db import models
from django.contrib.auth.models import AbstractUser
class User(AbstractUser):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=30)
    is_verified = models.BooleanField(default=False)
    token_last_expired = models.DateTimeField(null=True, blank=True)
    token_invalidated_at = models.DateTimeField(null=True, blank=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']