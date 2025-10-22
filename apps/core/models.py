from django.db import models
from django.contrib.auth.models import AbstractUser

from apps.core.managers import UserManager

class NullBlankCharField(models.CharField):
    def get_prep_value(self, value):
        value = super().get_prep_value(value)
        if value == "":
            return None
        return value

ROLE_CHOICES = [
    ('P', 'patient'),
    ('D', 'dentist'),
    ('A', 'admin'),
]
# Create your models here.
class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True, blank=False, null=False)
    national_code = NullBlankCharField(max_length=10, unique=True, blank=True, null=True)
    phone_number = NullBlankCharField(max_length=13, unique=True, blank=True, null=True)
    role = models.CharField(choices=ROLE_CHOICES, default='P', max_length=1)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.email.split('@')[0]
