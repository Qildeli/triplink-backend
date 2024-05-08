from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.tours.views import TourViewSet

router = DefaultRouter()
router.register(r"", TourViewSet, basename="provider")

urlpatterns = [
    path("", include(router.urls)),
]
