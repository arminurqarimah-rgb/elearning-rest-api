from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PenggunaViewSet,
    KelasViewSet,
    MateriViewSet,
    TugasViewSet,
)

router = DefaultRouter()
router.register(r"pengguna", PenggunaViewSet)
router.register(r"kelas", KelasViewSet)
router.register(r"materi", MateriViewSet)
router.register(r"tugas", TugasViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
