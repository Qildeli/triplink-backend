from rest_framework.filters import SearchFilter
from rest_framework.generics import CreateAPIView, DestroyAPIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny

from apps.permissions import IsAdminOrOwner, IsProvider
from apps.tours.models import Tour, TourImage
from apps.tours.serializers import TourImageSerializer, TourSerializer
from apps.utils.pagination import StandardResultsSetPagination


class TourViewSet(ModelViewSet):
    """Standard endpoints for tours"""

    serializer_class = TourSerializer
    queryset = Tour.objects.all()
    permission_classes = (
        # IsProvider,
        # IsAdminOrOwner,
        AllowAny,
    )
    pagination_class = StandardResultsSetPagination
    filter_backends = (SearchFilter,)
    search_fields = (
        "tour_name",
        "location",
    )
    ordering = ("start_date",)


class TourImageCreate(CreateAPIView):
    permission_classes = (
        # IsProvider,
        # IsAdminOrOwner,
        AllowAny,
    )
    serializer_class = TourImageSerializer


class TourImageDestroy(DestroyAPIView):
    permission_classes = (
        # IsProvider,
        # IsAdminOrOwner,
        AllowAny,
    )
    queryset = TourImage.objects.all()
    serializer_class = TourImageSerializer
