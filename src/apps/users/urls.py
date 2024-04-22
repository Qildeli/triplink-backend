from django.urls import path

from apps.users.views import LoginView, RefreshTokenCustomView

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("token/refresh/", RefreshTokenCustomView.as_view(), name="token_refresh"),
]
