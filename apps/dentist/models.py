from django.conf import settings
from django.db import models

from apps.service.models import Service


# Create your models here.
class Dentist(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='dentist')
    specialization = models.CharField(max_length=40, blank=True,  null=True)
    license_number = models.CharField(max_length=30, unique=True, blank=True, null=True)
    services =models.ManyToManyField(Service, related_name='dentists_service', blank=True)


class TimeSlot(models.Model):
    TIME_CHOICES = [
        (f"{start_time} - {start_time+1}", f"{start_time} - {start_time+1}") for start_time in range(7, 18)
    ]
    dentist = models.ForeignKey(Dentist, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.CharField(choices=TIME_CHOICES)
    available = models.BooleanField(default=True)

    class Meta:
        unique_together = ('dentist', 'date', 'time')

    def __str__(self):
        return f"{self.date}, {self.time}"
