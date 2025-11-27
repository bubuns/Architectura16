from django.db import models


class Flight(models.Model):
    STATUS_CHOICES = [
        ('По расписанию', 'По расписанию'),
        ('Задержан', 'Задержан'),
    ]
    
    flight_number = models.CharField(max_length=50, verbose_name='Номер рейса')
    departure_city = models.CharField(max_length=100, verbose_name='Город вылета')
    arrival_city = models.CharField(max_length=100, verbose_name='Город прилета')
    departure_time = models.DateTimeField(verbose_name='Время вылета')
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        verbose_name='Статус'
    )
    
    class Meta:
        verbose_name = 'Авиарейс'
        verbose_name_plural = 'Авиарейсы'
        ordering = ['departure_time']
    
    def __str__(self):
        return f"{self.flight_number} - {self.departure_city} → {self.arrival_city}"
