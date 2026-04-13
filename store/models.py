from django.db import models

# Create your models here.
from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Grains', 'Grains & Pulses'),
        ('Essentials', 'Daily Essentials'),
        ('Dairy', 'Dairy & Fresh'),
    ]

    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Essentials')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name