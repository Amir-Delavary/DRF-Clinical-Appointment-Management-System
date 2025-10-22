import jdatetime
from django.contrib.auth import get_user_model
from django.db import transaction

from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from rest_framework.validators import UniqueTogetherValidator

from apps.core.api.serializers import UserProfilePrivateSerializer, UserProfilePublicSerializer
from apps.dentist.models import Dentist, TimeSlot
from apps.service.api.serializers import ServiceDetailSerializer
from apps.service.models import Service


# Current Dentist
class CurrentDentistDefault:
    requires_context = True

    def __call__(self, serializer_field):
        return serializer_field.context['request'].user.dentist

    def __repr__(self):
        return '%s()' % self.__class__.__name__


# Dentist public profile serializer
class DentistPublicSerializer(serializers.ModelSerializer):
    user = UserProfilePublicSerializer(read_only=True)
    services = ServiceDetailSerializer(read_only=True, many=True)
    class Meta:
        model = Dentist
        fields = ('id', 'user' ,'specialization', 'services')

# Dentist private profile serializer
class DentistPrivateSerializer(serializers.ModelSerializer):
    user = UserProfilePrivateSerializer()
    services = ServiceDetailSerializer(read_only=True, many=True)
    class Meta:
        model = Dentist
        fields = ('id', 'user' ,'specialization', 'license_number', 'services')
        read_only_fields = ('services',)

    @transaction.atomic()
    def update(self, instance, validated_data):
        user_data = validated_data.pop('user')

        user_instance = instance.user
        for attr, value in user_data.items():
            setattr(user_instance, attr, value)
        user_instance.save()

        return super().update(instance, validated_data)

    def validate(self, attrs):
        if self.instance:
            errors = {}
            user_data = attrs.get('user')
            national_code = user_data.get('national_code')
            if national_code and get_user_model().objects.filter(national_code=national_code).exclude(id=self.instance.user.id).exists():
                errors["national_code"] = "user with this national code already exists."
            phone_number = user_data.get('phone_number')
            if phone_number and get_user_model().objects.filter(phone_number=phone_number).exclude(id=self.instance.user.id).exists():
                errors["phone_number"] = "user with this phone number already exists."

            if errors:
                raise ValidationError(errors)

        return super().validate(attrs)




# TimeSlot serializer
class TimeSlotSerializer(serializers.ModelSerializer):
    date = serializers.SerializerMethodField()

    class Meta:
        model = TimeSlot
        fields = ('id', 'dentist', 'date', 'time', 'available')
    def get_date(self, obj):
        if obj.date:
            return jdatetime.date.fromgregorian(date=obj.date).strftime('%d/%m/%Y')


class TimeSlotDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeSlot
        fields = ('id', 'date', 'time')

# TimeSlot create serializer
class TimeSlotCreateSerializer(serializers.ModelSerializer):
    dentist = serializers.HiddenField(default=CurrentDentistDefault())
    class Meta:
        model = TimeSlot
        fields = ('id', 'dentist', 'date', 'time', 'available')
        read_only_fields = ['available']

        validators = [
            UniqueTogetherValidator(
                queryset=TimeSlot.objects.all(),
                fields=['dentist', 'date', 'time'],
                message='This time with this dentist exist.',
            ),
        ]


# Service Serializer
class DentistAddServiceSerializer(serializers.Serializer):
    service = serializers.PrimaryKeyRelatedField(
        queryset= Service.objects.filter(is_active=True),
        label='Service',
    )
