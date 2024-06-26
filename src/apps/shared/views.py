from rest_framework import generics
from rest_framework.permissions import AllowAny

from apps.shared.models import PhoneCode
from apps.shared.serializers import PhoneCodeSerializer


class PhoneCodeListCreate(generics.ListCreateAPIView):
    """GET and POST endpoints for PhoneCode model"""

    serializer_class = PhoneCodeSerializer
    permission_classes = (AllowAny,)
    queryset = PhoneCode.objects.all()
