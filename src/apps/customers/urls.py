from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CustomerRegisterView, CustomerViewSet

router = DefaultRouter()
router.register(r"", CustomerViewSet, basename="customer")

urlpatterns = [
    path("register/", CustomerRegisterView.as_view(), name="auth_register"),
    path("", include(router.urls)),
]
