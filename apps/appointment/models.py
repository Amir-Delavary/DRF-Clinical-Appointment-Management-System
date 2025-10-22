import uuid

from django.db import models

from apps.patient.models import Patient
from apps.dentist.models import TimeSlot
from apps.service.models import Service


# Create your models here.
class Appointment(models.Model):
    STATUS_CHOICES = [
        ('R', 'reserved'),
        ('E', 'Expired'),
    ]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    timeslot = models.OneToOneField(TimeSlot, on_delete=models.PROTECT, related_name='appointment')
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    status = models.CharField(choices=STATUS_CHOICES, default='R', max_length=1)
    tracking_code = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Appointment for {self.patient} with {self.timeslot.dentist} at {self.timeslot.date}, {self.timeslot.time}"

    def save(self, *args, **kwargs):
        if self.pk is None:
            self.timeslot.available = False
            self.timeslot.save()
        super().save(*args, **kwargs)
