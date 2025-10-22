from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.mixins import RetrieveModelMixin, UpdateModelMixin, CreateModelMixin, DestroyModelMixin, \
    ListModelMixin
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ReadOnlyModelViewSet, GenericViewSet

from .filters import TimeSlotFilter, DentistFilter
from apps.dentist.models import Dentist, TimeSlot
from .permissions import IsDentist
from .serializers import DentistPublicSerializer, DentistPrivateSerializer, TimeSlotSerializer, \
    DentistAddServiceSerializer, ServiceDetailSerializer, TimeSlotCreateSerializer


# dentists/ Public
class DentistViewSet(ReadOnlyModelViewSet):
    queryset = Dentist.objects.select_related('user').prefetch_related('services').all()
    serializer_class = DentistPublicSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend]
    filterset_class = DentistFilter
    lookup_value_regex = r'\d+'




# dentists/me Private
class DentistProfileViewSet(RetrieveModelMixin, UpdateModelMixin, GenericViewSet):
    permission_classes = [IsAuthenticated, IsDentist]
    serializer_class = DentistPrivateSerializer
    def get_object(self):
        queryset = Dentist.objects.all()
        optimized_queryset = queryset.select_related('user').prefetch_related('services')
        return get_object_or_404(optimized_queryset, user=self.request.user)


# dentists/me/timeslots  Add and Get timeslots
class DentistTimeSlotViewSet(ListModelMixin, RetrieveModelMixin,CreateModelMixin, DestroyModelMixin, GenericViewSet):
    permission_classes = [IsAuthenticated, IsDentist]
    def get_serializer_class(self):
        if self.action == 'create':
            return TimeSlotCreateSerializer
        return TimeSlotSerializer

    def get_queryset(self):
        return TimeSlot.objects.filter(dentist=self.request.user.dentist)

    def perform_destroy(self, instance):
        if not instance.available:
            raise ValidationError({'time_slot': 'this time reserved cant cancel talk with owner'})
        instance.delete()


class DentistServiceViewSet(GenericViewSet):
    permission_classes = [IsAuthenticated, IsDentist]
    def get_queryset(self):
        dentist = get_object_or_404(Dentist, user=self.request.user)
        return dentist.services.all()

    def get_serializer_class(self):
        if self.action == 'create':
            return DentistAddServiceSerializer
        return ServiceDetailSerializer

    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    def create(self, request):
        dentist = get_object_or_404(Dentist, user=request.user)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service_to_add = serializer.validated_data['service']

        dentist.services.add(service_to_add)
        return Response({'status': 'Service added successfully'}, status=status.HTTP_201_CREATED)

    def destroy(self, request, pk=None):
        instance = self.get_object()
        dentist = get_object_or_404(Dentist, user=self.request.user)
        dentist.services.remove(instance)

        return Response(status=status.HTTP_204_NO_CONTENT)



class TimeSlotViewSet(ReadOnlyModelViewSet):
    queryset = TimeSlot.objects.all()
    serializer_class = TimeSlotSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend]
    filterset_class = TimeSlotFilter
    def get_queryset(self):
        return TimeSlot.objects.filter(available=True)
