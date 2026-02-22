from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminStaffOrOwnerReadOnly(BasePermission):
    """
    Admin/Staff full access
    Student can view own payments
    """

    def has_permission(self, request, view):
        if request.user.role in ["ADMIN", "STAFF"]:
            return True
        return request.method in SAFE_METHODS

    def has_object_permission(self, request, view, obj):
        if request.user.role in ["ADMIN", "STAFF"]:
            return True
        return obj.student == request.user