from rest_framework.generics import CreateAPIView, DestroyAPIView
from rest_framework.viewsets import ModelViewSet

from apps.permissions import IsAdminOrOwner, IsProvider
from apps.tours.models import Tour, TourImage
from apps.tours.serializers import TourImageSerializer, TourSerializer


class TourViewSet(ModelViewSet):
    """Standard endpoints for tours"""

    serializer_class = TourSerializer
    queryset = Tour.objects.all()
    permission_classes = (
        IsProvider,
        IsAdminOrOwner,
    )


class TourImageCreate(CreateAPIView):
    permission_classes = (
        IsProvider,
        IsAdminOrOwner,
    )
    serializer_class = TourImageSerializer


class TourImageDestroy(DestroyAPIView):
    permission_classes = (
        IsProvider,
        IsAdminOrOwner,
    )
    queryset = TourImage.objects.all()
    serializer_class = TourImageSerializer
