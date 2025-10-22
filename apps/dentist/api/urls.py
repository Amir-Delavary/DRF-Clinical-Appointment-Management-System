from django.urls import path, include

from apps.dentist.api.views import DentistProfileViewSet, DentistTimeSlotViewSet, DentistServiceViewSet

dentist_profile_urlpatterns =[
    path('', DentistProfileViewSet.as_view({'get': 'retrieve', 'put': 'update'}),
         name='dentist-my-profile'),
]

dentist_timeslot_urlpatterns = [
    path('', DentistTimeSlotViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='dentist-timeslot-list'),
    path('<int:pk>/', DentistTimeSlotViewSet.as_view({'get': 'retrieve', 'delete': 'destroy'}),
         name='dentist-timeslot-detail'),
]

dentist_service_urlpatterns = [
    path('', DentistServiceViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='dentist-service-list'),
    path('<int:pk>/', DentistServiceViewSet.as_view({'get': 'retrieve', 'delete': 'destroy'}),
         name='dentist-service-detail')
]

urlpatterns = [
    path('', include(dentist_profile_urlpatterns)),
    path('timeslots/', include(dentist_timeslot_urlpatterns)),
    path('services/', include(dentist_service_urlpatterns)),
]
