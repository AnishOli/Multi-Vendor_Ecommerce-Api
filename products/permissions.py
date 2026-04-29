from rest_framework.permissions import BasePermission

class IsVendorOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user.is_authenticated and obj.vendor.user == request.user