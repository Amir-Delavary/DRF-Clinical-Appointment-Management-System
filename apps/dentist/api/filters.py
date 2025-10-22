from django_filters import FilterSet, NumberFilter, DateFilter
from apps.dentist.models import TimeSlot, Dentist


class TimeSlotFilter(FilterSet):
    dentist_id = NumberFilter(field_name='dentist_id')

    date_after = DateFilter(field_name='date', lookup_expr='gte')

    date_before = DateFilter(field_name='date', lookup_expr='lte')

    class Meta:
        model = TimeSlot
        fields = ['dentist_id', 'date_after', 'date_before']


class DentistFilter(FilterSet):
    services_id = NumberFilter(field_name='services')
    class Meta:
        model = Dentist
        fields = ['services_id']
