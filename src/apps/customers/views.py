from drf_spectacular.utils import extend_schema
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet

from apps.customers.models import Customer
from apps.customers.serializers import (
    CustomerRegisterSerializer,
    CustomerSerializer,
)


class CustomerViewSet(ModelViewSet):
    """Standard endpoints for customers"""

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


@extend_schema(tags=["Auth"])
class CustomerRegisterView(CreateAPIView):
    queryset = Customer.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = CustomerRegisterSerializer
