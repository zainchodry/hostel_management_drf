from rest_framework.permissions import BasePermission


class IsStudentOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.student == request.user


class IsAdminUserCustom(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "ADMIN"