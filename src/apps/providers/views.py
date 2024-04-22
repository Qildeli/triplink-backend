from drf_spectacular.utils import extend_schema
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet

from apps.customers.models import Customer
from apps.providers.serializers import (
    ProviderRegisterSerializer,
    ProviderSerializer,
)


class ProviderViewSet(ModelViewSet):
    """Standard endpoints for customers"""

    queryset = Customer.objects.all()
    serializer_class = ProviderSerializer


@extend_schema(tags=["Auth"])
class ProviderRegisterView(CreateAPIView):
    queryset = Customer.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = ProviderRegisterSerializer
