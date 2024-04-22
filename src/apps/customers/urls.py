from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CustomerViewSet, CustomerRegisterView

router = DefaultRouter()
router.register(r'', CustomerViewSet, basename='customer')

urlpatterns = [
    path('register/', CustomerRegisterView.as_view(), name='auth_register'),
    path('', include(router.urls)),
]
