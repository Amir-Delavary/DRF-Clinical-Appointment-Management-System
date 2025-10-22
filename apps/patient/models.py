from django.conf import settings
from django.db import models

from apps.dentist.models import Dentist


# Create your models here.
class Patient(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='patient')
    emergency_contact = models.CharField(max_length=13, blank=True, null=True)
    insurance_info = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"


class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='patient_medical')
    dentist = models.ForeignKey(Dentist, on_delete=models.CASCADE, related_name='dentist_medical')
    date = models.DateTimeField(auto_now_add=True)
    diagnosis = models.TextField(max_length=255)
    treatment_details= models.TextField(max_length=255)


class Allergy(models.Model):
    SEVERITY_CHOICES = (
        ('m', 'mild'),
        ('mo', 'moderate'),
        ('e', 'extreme'),
    )
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    severity = models.CharField(choices=SEVERITY_CHOICES)
    reaction_description = models.TextField(max_length=255)
