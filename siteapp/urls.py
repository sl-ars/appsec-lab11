from django.contrib import admin
from django.urls import path, include
from core.views import home, logout_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path("oidc/", include("mozilla_django_oidc.urls")),
    path("", home, name="home"),
    path("logout/", logout_view, name="logout"),
]
