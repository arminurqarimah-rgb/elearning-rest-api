from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("Belajar/", include("Belajar.urls")),
    path("api/", include("Pembelajaran_Online.api.urls")),
]