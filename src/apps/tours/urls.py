from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.tours.views import TourImageCreate, TourImageDestroy, TourViewSet

router = DefaultRouter()
router.register(r"", TourViewSet, basename="tour")

urlpatterns = [
    path("upload_image/", TourImageCreate.as_view(), name="upload_tour_image"),
    path("image/<int:pk>", TourImageDestroy.as_view(), name="delete_tour_image"),
    path("", include(router.urls)),
]
