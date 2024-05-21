from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.viewsets import ModelViewSet

from apps.tours.models import Tour
from apps.tours.serializers import TourSerializer


class TourViewSet(ModelViewSet):
    """Standard endpoints for tours"""

    serializer_class = TourSerializer
    queryset = Tour.objects.all()
    permission_classes = (IsAuthenticatedOrReadOnly,)
