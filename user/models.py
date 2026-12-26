from django.db import models
class User(AbstractBaseUser, PermissionsMixin):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=30)
    is_verified = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    token_last_expired = models.DateTimeField(null=True)
    token_invalidated_at = models.DateTimeField(null=True, blank=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []