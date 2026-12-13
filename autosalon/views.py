from django.shortcuts import render

# Create your views here.
from rest_framework.generics import ListAPIView, CreateAPIView, DestroyAPIView, UpdateAPIView
from .models import Avtosalon, Transport
from .serializers import AvtosalonSerializer, TransportSerializer


class AvtosalonListApiView(ListAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class TransportListApiView(ListAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer



class TransportCreateApiView(CreateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportDeleteApiView(DestroyAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportEditApiView(UpdateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer