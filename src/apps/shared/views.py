from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import AllowAny

from apps.shared.models import PhoneCode
from apps.shared.serializers import PhoneCodeSerializer


class PhoneCodeList(generics.ListCreateAPIView):
    queryset = PhoneCode.objects.all()
    serializer_class = PhoneCodeSerializer
    permission_classes = (AllowAny,)
