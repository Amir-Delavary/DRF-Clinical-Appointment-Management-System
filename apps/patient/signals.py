from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.patient.models import Patient
from config.settings import AUTH_USER_MODEL


@receiver(post_save, sender=AUTH_USER_MODEL, dispatch_uid="create_patient_profile_on_user_creation")
def create_patient_profile(sender, instance, created, **kwargs):
    if created and instance.role == 'P':
        Patient.objects.create(user=instance)
        print(f"patient profile created{instance.email}")
