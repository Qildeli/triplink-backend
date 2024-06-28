from rest_framework import generics

from apps.permissions import IsAdminOrReadOnly
from apps.shared.models import PhoneCode
from apps.shared.serializers import PhoneCodeSerializer


class PhoneCodeListCreate(generics.ListCreateAPIView):
    """GET and POST endpoints for PhoneCode model"""

    serializer_class = PhoneCodeSerializer
    permission_classes = (IsAdminOrReadOnly,)
    queryset = PhoneCode.objects.all()
