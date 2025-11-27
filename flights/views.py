from rest_framework import viewsets
from rest_framework.response import Response
from .models import Flight
from .serializers import FlightSerializer


class FlightViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с авиарейсами.
    Предоставляет CRUD операции и List.
    """
    queryset = Flight.objects.all()
    serializer_class = FlightSerializer
