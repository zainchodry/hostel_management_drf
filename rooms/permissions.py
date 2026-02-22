from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrStaffOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user.role in ["ADMIN", "STAFF"]