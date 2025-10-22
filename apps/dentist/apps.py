from django.apps import AppConfig


class DentistConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.dentist'

    def ready(self):
        import apps.dentist.signals
