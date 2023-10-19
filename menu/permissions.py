from rest_framework.permissions import BasePermission, SAFE_METHODS
from . import models


class IsSuperUser(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_superuser )


class IsSuperUserOrStaffReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        return bool(
        	# get access to authors readonly
            request.method in SAFE_METHODS and
            request.user and
            request.user.is_staff or
            # get access to superuser full
            request.user and
            request.user.is_superuser
        )
class IsSuperUserOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.method in SAFE_METHODS or
            request.user and
            request.user.is_superuser
        )


class IsStaffOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.method in SAFE_METHODS or
            request.user and
            request.user.is_staff
        )


class IsSuperUserOrReadOnly_(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return bool(
        	# get access to superuser
        	request.user.is_authenticated and
        	request.user.is_superuser
        )


class IsStaffOrReadOnly_(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return bool(
        	# get access to superuser
        	request.user.is_authenticated and
        	request.user.is_staff
        )


class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user