from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAdminOrOwner(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_superuser or request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_superuser or obj.user == request.user


class IsAdminOrOwnerOrSafeForProvider(BasePermission):
    """
    Custom permission to:
    - Allow access to safe methods (GET, HEAD, OPTIONS) for providers.
    - Allow all methods for admins.
    - Allow all methods for customers only if they are the owner of the booking.
    """

    def has_permission(self, request, view):
        user = request.user

        # Allow access if the user is an admin
        if user and user.is_superuser:
            return True

        # Allow access to safe methods for providers
        if user and user.role == "provider":
            return request.method in SAFE_METHODS

        # Allow access for authenticated users (further checks are done in has_object_permission)
        return user and user.is_authenticated

    def has_object_permission(self, request, view, obj):
        user = request.user

        # Allow access if the user is an admin
        if user and user.is_superuser:
            return True

        # Allow access if the user is the owner of the object and is a customer
        if obj.user == user and user.role == "customer":
            return True

        # Allow safe methods for providers
        if user.role == "provider" and request.method in SAFE_METHODS:
            return True

        return False


class IsProvider(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        return (
            request.user.is_superuser
            or request.user
            and request.user.is_authenticated
            and request.user.role == "provider"
        )


class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_superuser

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_superuser
