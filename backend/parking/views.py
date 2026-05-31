from decimal import Decimal

from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Tariff, ParkingSession
from .serializers import TariffSerializer, ParkingSessionSerializer


@api_view(['GET', 'PUT'])
def tariff(request):
    instance = Tariff.objects.first()

    if request.method == 'GET':
        if not instance:
            return Response({'detail': 'Тариф не задан.'}, status=status.HTTP_404_NOT_FOUND)
        return Response(TariffSerializer(instance).data)

    serializer = TariffSerializer(instance, data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    serializer.save()
    return Response(serializer.data)


@api_view(['GET', 'POST'])
def sessions(request):
    if request.method == 'GET':
        all_sessions = ParkingSession.objects.all()
        return Response(ParkingSessionSerializer(all_sessions, many=True).data)

    serializer = ParkingSessionSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['POST'])
def end_session(request, pk):
    try:
        session = ParkingSession.objects.get(pk=pk)
    except ParkingSession.DoesNotExist:
        return Response({'detail': 'Сессия не найдена.'}, status=status.HTTP_404_NOT_FOUND)

    if session.ended_at:
        return Response({'detail': 'Сессия уже завершена.'}, status=status.HTTP_400_BAD_REQUEST)

    tariff = Tariff.objects.first()
    if not tariff:
        return Response({'detail': 'Тариф не задан.'}, status=status.HTTP_400_BAD_REQUEST)

    session.ended_at = timezone.now()
    duration_seconds = (session.ended_at - session.started_at).total_seconds()
    duration_hours = Decimal(str(duration_seconds)) / Decimal(3600)
    session.total_cost = round(duration_hours * tariff.price_per_hour, 2)
    session.save()

    return Response(ParkingSessionSerializer(session).data)
