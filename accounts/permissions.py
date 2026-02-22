from rest_framework.permissions import BasePermission


class IsOwnerOrAdmin(BasePermission):
    """
    User can access own profile
    Admin can access all
    """

    def has_object_permission(self, request, view, obj):
        if request.user.role == "ADMIN":
            return True
        return obj.user == request.user