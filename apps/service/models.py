from django.db import models

# Create your models here.
class Service(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(max_length=255)
    base_price = models.DecimalField(max_digits=10, decimal_places=0)
    category = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
