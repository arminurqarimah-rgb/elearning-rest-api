from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    PenggunaViewSet,
    MataKuliahViewSet,
    KelasViewSet,
    PendaftaranKelasViewSet,
    MateriViewSet,
    TugasViewSet,
    PengumpulanTugasViewSet,
    KuisViewSet,
    HasilKuisViewSet,
    UjianViewSet,
    HasilUjianViewSet,
    PenilaianViewSet,
    PengumumanViewSet,
    DiskusiViewSet,
)

router = DefaultRouter()
router.register(r"pengguna", PenggunaViewSet, basename="pengguna")
router.register(r"mata-kuliah", MataKuliahViewSet, basename="mata-kuliah")
router.register(r"kelas", KelasViewSet, basename="kelas")
router.register(r"pendaftaran-kelas", PendaftaranKelasViewSet, basename="pendaftaran-kelas")
router.register(r"materi", MateriViewSet, basename="materi")
router.register(r"tugas", TugasViewSet, basename="tugas")
router.register(r"pengumpulan-tugas", PengumpulanTugasViewSet, basename="pengumpulan-tugas")
router.register(r"kuis", KuisViewSet, basename="kuis")
router.register(r"hasil-kuis", HasilKuisViewSet, basename="hasil-kuis")
router.register(r"ujian", UjianViewSet, basename="ujian")
router.register(r"hasil-ujian", HasilUjianViewSet, basename="hasil-ujian")
router.register(r"penilaian", PenilaianViewSet, basename="penilaian")
router.register(r"pengumuman", PengumumanViewSet, basename="pengumuman")
router.register(r"diskusi", DiskusiViewSet, basename="diskusi")

urlpatterns = [
    path("", include(router.urls)),
]