from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.generics import CreateAPIView, DestroyAPIView
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from apps.permissions import IsAdminOrOwner, IsProvider
from apps.tours.filters import TourFilter
from apps.tours.models import Tour, TourImage
from apps.tours.serializers import TourImageSerializer, TourSerializer
from apps.utils.pagination import StandardResultsSetPagination


class TourViewSet(ModelViewSet):
    """Standard endpoints for tours"""

    serializer_class = TourSerializer
    queryset = Tour.objects.all()
    permission_classes = (
        IsProvider,
        IsAdminOrOwner,
    )
    pagination_class = StandardResultsSetPagination
    filter_backends = (SearchFilter, DjangoFilterBackend, OrderingFilter)
    filterset_class = TourFilter
    search_fields = (
        "tour_name",
        "location",
    )
    ordering_fields = (
        "start_date",
        "views_count",
        "created_at",
    )  # Custom ordering
    ordering = ("start_date",)  # Default ordering

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.increment_views()
        serializer = self.get_serializer(instance)
        return Response(serializer.data, status=status.HTTP_200_OK)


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
