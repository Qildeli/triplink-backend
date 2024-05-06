from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProviderRegisterView, ProviderViewSet

router = DefaultRouter()
router.register(r'', ProviderViewSet, basename='provider')

urlpatterns = [
    path('register/', ProviderRegisterView.as_view(), name='auth_register'),
    path('', include(router.urls)),
]
