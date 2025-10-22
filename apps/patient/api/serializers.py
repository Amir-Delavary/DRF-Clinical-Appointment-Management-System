from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from apps.patient.models import Patient, MedicalRecord, Allergy
from apps.core.api.serializers import UserProfilePrivateSerializer, UserProfilePublicSerializer


# Public Profile
class PatientPublicSerializer(serializers.ModelSerializer):
    user = UserProfilePublicSerializer(read_only=True)
    class Meta:
        model = Patient
        fields = ('id', 'user', 'emergency_contact', 'insurance_info')
        read_only_fields = ('emergency_contact', 'insurance_info')

# Private Profile
class PatientPrivateSerializer(serializers.ModelSerializer):
    user = UserProfilePrivateSerializer()
    class Meta:
        model = Patient
        fields = ('id', 'user', 'emergency_contact', 'insurance_info')

    def update(self, instance, validated_data):
        user_data = validated_data.pop('user')

        user_instance = instance.user
        for attr, value in user_data.items():
            setattr(user_instance, attr, value)
        user_instance.save()

        return super().update(instance, validated_data)

    def validate(self, attrs):
        if self.instance:
            user_data = attrs.get('user')
            national_code = user_data.get('national_code')
            if national_code and get_user_model().objects.filter(national_code=national_code).exclude(id=self.instance.user.id).exists():
                raise ValidationError({"national_code": "user with this national code already exists."})
            phone_number = user_data.get('phone_number')
            if phone_number and get_user_model().objects.filter(phone_number=phone_number).exclude(id=self.instance.user.id).exists():
                raise ValidationError({"phone_number": "user with this phone number already exists."})

        return super().validate(attrs)


# MedicalRecord Serializer
class MedicalRecordSerializer(serializers.ModelSerializer):
    patient = UserProfilePublicSerializer(read_only=True, source='patient.user')
    class Meta:
        model = MedicalRecord
        fields = ('id', 'patient', 'dentist', 'diagnosis', 'treatment_details', 'date')
        read_only_fields = ('dentist', 'date')


# Allergy Serializer
class AllergySerializer(serializers.ModelSerializer):
    patient = UserProfilePublicSerializer(read_only=True, source='patient.user')
    class Meta:
        model = Allergy
        fields = ('id', 'patient', 'name', 'severity', 'reaction_description')
        read_only_fields = ('dentist',)
