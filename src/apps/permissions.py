from rest_framework import permissions
from rest_framework.permissions import SAFE_METHODS


class IsAdminOrOwner(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS or request.user.is_superuser:
            return True

        if owner_type := request.data.get("owner_type"):
            return owner_type == "provider"

        if owner_id := request.data.get("owner_id"):
            return owner_id == request.user.provider.id

        return True

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        return request.user.is_superuser or (
            hasattr(request.user, "provider")
            and request.user.provider == obj.owner_object
        )
