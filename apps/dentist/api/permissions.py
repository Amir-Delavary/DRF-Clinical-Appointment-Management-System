from rest_framework.permissions import BasePermission


class IsDentist(BasePermission):
    def has_permission(self, request, view):
        return hasattr(request.user, 'dentist')


class IsAdminOrDentist(BasePermission):
    def has_permission(self, request, view):
        return bool(hasattr(request.user, 'dentist') or request.user.is_staff)

