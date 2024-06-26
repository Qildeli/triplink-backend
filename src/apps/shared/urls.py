from django.urls import path

from apps.shared.views import PhoneCodeListCreate

urlpatterns = [
    path("phone-code", PhoneCodeListCreate.as_view(), name="phone-code-create"),
]
