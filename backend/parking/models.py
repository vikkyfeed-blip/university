from django.db import models


class Tariff(models.Model):
    price_per_hour = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        verbose_name = 'Тариф'


class ParkingSession(models.Model):
    car_number = models.CharField(max_length=20)
    owner_name = models.CharField(max_length=100)
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(null=True, blank=True)
    total_cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    class Meta:
        verbose_name = 'Парковочная сессия'
        ordering = ['-started_at']
