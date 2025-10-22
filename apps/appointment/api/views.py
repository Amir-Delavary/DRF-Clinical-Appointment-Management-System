from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from .permissions import AppointmentPermission
from ..models import Appointment
from .serializers import AppointmentDetailSerializer, AppointmentCreateSerializer  # Better to have a separate one for create
from ...patient.api.permissions import IsPatient


class AppointmentViewSet(ModelViewSet):
    queryset = Appointment.objects.all()
    permission_classes = [IsAuthenticated, AppointmentPermission]

    def get_serializer_class(self):
        if self.action == 'create':
            return AppointmentCreateSerializer
        return AppointmentDetailSerializer

    def get_queryset(self):
        user = self.request.user
        base_queryset = Appointment.objects.all()

        if hasattr(user, 'patient'):
            queryset = base_queryset.filter(patient=user.patient)
        elif hasattr(user, 'dentist'):
            queryset = base_queryset.filter(timeslot__dentist=user.dentist)
        elif user.is_staff or user.is_superuser:
            queryset = base_queryset
        else:
            return Appointment.objects.none()

        return queryset.select_related(
            'patient__user',
            'timeslot__dentist__user',
            'service'
        )

    def perform_create(self, serializer):
        serializer.save(patient=self.request.user.patient)

    def perform_destroy(self, instance):
        instance.timeslot.available = True
        instance.timeslot.save()
        instance.delete()
