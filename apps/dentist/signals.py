from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.dentist.models import Dentist
from config.settings import AUTH_USER_MODEL


@receiver(post_save, sender=AUTH_USER_MODEL, dispatch_uid="create_dentist_profile_on_user_creation")
def create_dentist_profile(sender, instance, created, **kwargs):
    if created and instance.role == 'D':
        Dentist.objects.create(user=instance)
        print(f"dentist profile created{instance.email}")
