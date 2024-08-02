from drf_spectacular.utils import extend_schema
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet

from apps.providers.models import Provider
from apps.providers.serializers import (
    ProviderRegisterSerializer,
    ProviderSerializer,
)


class ProviderViewSet(ModelViewSet):
    """Standard endpoints for customers"""

    queryset = Provider.objects.all()
    serializer_class = ProviderSerializer


@extend_schema(tags=["auth"])
class ProviderRegisterView(CreateAPIView):
    queryset = Provider.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = ProviderRegisterSerializer
