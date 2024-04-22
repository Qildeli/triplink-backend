from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet

from apps.customers.models import Customer
from apps.customers.serializers import CustomerSerializer, CustomerRegisterSerializer


class CustomerViewSet(ModelViewSet):
    """Standard endpoints for customers"""

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


class CustomerRegisterView(CreateAPIView):
    queryset = Customer.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = CustomerRegisterSerializer
