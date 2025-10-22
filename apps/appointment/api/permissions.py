from rest_framework.permissions import BasePermission, SAFE_METHODS


class AppointmentPermission(BasePermission):
    def has_permission(self, request, view):
        if view.action == 'create':
            return hasattr(request.user, 'patient')
        return True

    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.is_staff or user.is_superuser:
            return True

        is_owner_patient = hasattr(user, 'patient') and obj.patient == user.patient
        is_owner_dentist = hasattr(user, 'dentist') and obj.timeslot.dentist == user.dentist

        if request.method in SAFE_METHODS:
            return is_owner_dentist or is_owner_patient
        elif request.method == 'DELETE':
            return is_owner_patient
        return False
