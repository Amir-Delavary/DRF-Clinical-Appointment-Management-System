from django.urls import path, include

from apps.patient.api.views import PatientProfileViewSet, PatientAllergyViewSet, PatientMedicalRecordViewSet

patient_profile_patterns = [
    path('', PatientProfileViewSet.as_view({'get': 'retrieve', 'put': 'update'}),
         name='patient-profile-me')
]

patient_allergy_patterns = [
    path('', PatientAllergyViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='patient-allergy-list'),
    path('<int:pk>/', PatientAllergyViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}),
         name='patient-allergy-detail'),
]

patient_medical_records_patterns = [
    path('', PatientMedicalRecordViewSet.as_view({'get': 'list'}),
         name='patient-medical-record-list'),
    path('<int:pk>/', PatientMedicalRecordViewSet.as_view({'get': 'retrieve'}),
         name='patient-medical-record-details'),
]


urlpatterns = [
    path('', include(patient_profile_patterns)),
    path('allergies/', include(patient_allergy_patterns)),
    path('medical-records/', include(patient_medical_records_patterns)),
]