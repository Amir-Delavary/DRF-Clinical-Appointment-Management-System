from rest_framework import serializers

from apps.appointment.models import Appointment
from apps.core.api.serializers import UserProfilePublicSerializer
from apps.dentist.models import TimeSlot
from apps.service.models import Service
from apps.dentist.api.serializers import TimeSlotDetailSerializer
from apps.service.api.serializers import ServiceDetailSerializer


class AppointmentCreateSerializer(serializers.ModelSerializer):
    timeslot = serializers.PrimaryKeyRelatedField(
        queryset=TimeSlot.objects.filter(available=True)
    )
    service = serializers.PrimaryKeyRelatedField(
        queryset=Service.objects.filter(is_active=True)
    )
    class Meta:
        model = Appointment
        fields = ('id', 'service', 'timeslot')



class AppointmentDetailSerializer(serializers.ModelSerializer):
    patient = UserProfilePublicSerializer(source='patient.user', read_only=True)
    timeslot = TimeSlotDetailSerializer(read_only=True)
    service = ServiceDetailSerializer(read_only=True)
    dentist = UserProfilePublicSerializer(source='timeslot.dentist.user', read_only=True)

    class Meta:
        model = Appointment
        fields = ('id', 'patient', 'dentist', 'service', 'timeslot', 'status', 'tracking_code')
