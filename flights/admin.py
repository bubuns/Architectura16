from django.contrib import admin
from .models import Flight


@admin.register(Flight)
class FlightAdmin(admin.ModelAdmin):
    list_display = ['flight_number', 'departure_city', 'arrival_city', 
                    'departure_time', 'status']
    list_filter = ['status', 'departure_city', 'arrival_city']
    search_fields = ['flight_number', 'departure_city', 'arrival_city']
    date_hierarchy = 'departure_time'
