from django.db import models

class MenuItem(models.Model):
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=50)
    is_veg = models.BooleanField(default=True)
    price = models.DecimalField(max_digits=7, decimal_places=2)

    def __str__(self):
        return self.name