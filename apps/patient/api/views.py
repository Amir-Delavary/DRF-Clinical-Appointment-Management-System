from rest_framework.filters import SearchFilter
from rest_framework.generics import get_object_or_404
from rest_framework.mixins import RetrieveModelMixin, DestroyModelMixin, UpdateModelMixin
from rest_framework.viewsets import GenericViewSet, ModelViewSet, ReadOnlyModelViewSet
from rest_framework.permissions import IsAuthenticated

# Imports for Spectacular

from apps.patient.models import Patient, MedicalRecord, Allergy
from .permissions import IsPatient
from .serializers import PatientPublicSerializer, PatientPrivateSerializer, MedicalRecordSerializer, AllergySerializer
from apps.dentist.api.permissions import IsDentist

# patients/  get and retrieve patients by dentist
class PatientViewSet(ReadOnlyModelViewSet):
    queryset = Patient.objects.select_related('user').all()
    serializer_class = PatientPublicSerializer
    permission_classes = [IsAuthenticated, IsDentist]
    filter_backends = [SearchFilter]
    search_fields = ['user_id__national_code']
    lookup_value_regex = r'\d+'


# patients/me  patient profile
class PatientProfileViewSet(RetrieveModelMixin, UpdateModelMixin, GenericViewSet):
    serializer_class = PatientPrivateSerializer
    permission_classes = [IsAuthenticated, IsPatient]

    def get_object(self):
        queryset = Patient.objects.all()
        optimized_queryset = queryset.select_related('user')
        return get_object_or_404(optimized_queryset, user=self.request.user)


# patients/me/allergies
class PatientAllergyViewSet(ModelViewSet):
    serializer_class = AllergySerializer
    permission_classes = [IsAuthenticated, IsPatient]
    def get_queryset(self):
        return Allergy.objects.select_related('patient').filter(patient=self.request.user.patient)

    def perform_create(self, serializer):
        serializer.save(patient=self.request.user.patient)


# patients/me/medical-records
class PatientMedicalRecordViewSet(ReadOnlyModelViewSet):
    serializer_class = MedicalRecordSerializer
    permission_classes = [IsAuthenticated, IsPatient]
    def get_queryset(self):
        return MedicalRecord.objects.select_related('patient').filter(patient=self.request.user.patient)



# patients/<id>/medical-record   write and see by dentist
class MedicalRecordViewSet(ModelViewSet):
    serializer_class = MedicalRecordSerializer
    permission_classes = [IsAuthenticated, IsDentist]
    lookup_value_regex = r'\d+'

    def get_queryset(self):
        patient_pk = self.kwargs['patient_pk']
        return MedicalRecord.objects.select_related('patient').filter(patient_id=patient_pk, dentist=self.request.user.dentist)

    def perform_create(self, serializer):
        patient = get_object_or_404(Patient, pk=self.kwargs['patient_pk'])
        serializer.save(dentist=self.request.user.dentist, patient=patient)


# patients/<id>/allergies can GET allergies by dentist
class AllergyViewSet(ReadOnlyModelViewSet):
    serializer_class = AllergySerializer
    permission_classes = [IsAuthenticated, IsDentist]
    lookup_value_regex = r'\d+'

    def get_queryset(self):
        patient_id = self.kwargs['patient_pk']
        return Allergy.objects.select_related('patient').filter(patient=patient_id)
