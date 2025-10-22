from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from rest_framework_nested import routers
from apps.service.api.views import ServiceViewSet
from apps.patient.api.views import PatientViewSet, MedicalRecordViewSet, AllergyViewSet
from apps.dentist.api.views import DentistViewSet, TimeSlotViewSet
from apps.appointment.api.views import AppointmentViewSet

router = routers.DefaultRouter()

# Service app router
router.register('services', ServiceViewSet)

# Patient app router
router.register('patients', PatientViewSet)

# Dentist app router
router.register('dentists', DentistViewSet)
router.register('timeslots', TimeSlotViewSet)

# Appointment app router
router.register('appointments', AppointmentViewSet)

# Patient Nested router
patient_router = routers.NestedDefaultRouter(router, 'patients', lookup='patient')
patient_router.register('medical-records', MedicalRecordViewSet, basename='patient-medical-records')
patient_router.register('allergies', AllergyViewSet, basename='patient-allergy')

api_urlpatterns = [
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.jwt')),
    path('', include(router.urls)),
    path('', include(patient_router.urls)),
    path('patients/me/', include('apps.patient.api.urls')),
    path('dentists/me/', include('apps.dentist.api.urls')),


    # Swagger route
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    # Optional UI:
    path('schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(api_urlpatterns)),
]
