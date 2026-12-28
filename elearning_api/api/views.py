from rest_framework import viewsets
from .models import (
    Pengguna,
    MataKuliah,
    Kelas,
    PendaftaranKelas,
    Materi,
    Tugas,
    PengumpulanTugas,
    Kuis,
    HasilKuis,
    Ujian,
    HasilUjian,
    Penilaian,
    Pengumuman,
    Diskusi,
)
from .serializers import (
    PenggunaSerializer,
    MataKuliahSerializer,
    KelasSerializer,
    PendaftaranKelasSerializer,
    MateriSerializer,
    TugasSerializer,
    PengumpulanTugasSerializer,
    KuisSerializer,
    HasilKuisSerializer,
    UjianSerializer,
    HasilUjianSerializer,
    PenilaianSerializer,
    PengumumanSerializer,
    DiskusiSerializer,
)


class PenggunaViewSet(viewsets.ModelViewSet):
    queryset = Pengguna.objects.all()
    serializer_class = PenggunaSerializer
    lookup_field = "id_pengguna"


class MataKuliahViewSet(viewsets.ModelViewSet):
    queryset = MataKuliah.objects.all()
    serializer_class = MataKuliahSerializer
    lookup_field = "id_mk"


class KelasViewSet(viewsets.ModelViewSet):
    queryset = Kelas.objects.all()
    serializer_class = KelasSerializer
    lookup_field = "id_kelas"


class PendaftaranKelasViewSet(viewsets.ModelViewSet):
    queryset = PendaftaranKelas.objects.all()
    serializer_class = PendaftaranKelasSerializer
    lookup_field = "id_pendaftaran"


class MateriViewSet(viewsets.ModelViewSet):
    queryset = Materi.objects.all()
    serializer_class = MateriSerializer
    lookup_field = "id_materi"


class TugasViewSet(viewsets.ModelViewSet):
    queryset = Tugas.objects.all()
    serializer_class = TugasSerializer
    lookup_field = "id_tugas"


class PengumpulanTugasViewSet(viewsets.ModelViewSet):
    queryset = PengumpulanTugas.objects.all()
    serializer_class = PengumpulanTugasSerializer
    lookup_field = "id_pengumpulan"


class KuisViewSet(viewsets.ModelViewSet):
    queryset = Kuis.objects.all()
    serializer_class = KuisSerializer
    lookup_field = "id_kuis"


class HasilKuisViewSet(viewsets.ModelViewSet):
    queryset = HasilKuis.objects.all()
    serializer_class = HasilKuisSerializer
    lookup_field = "id_hasil_kuis"


class UjianViewSet(viewsets.ModelViewSet):
    queryset = Ujian.objects.all()
    serializer_class = UjianSerializer
    lookup_field = "id_ujian"


class HasilUjianViewSet(viewsets.ModelViewSet):
    queryset = HasilUjian.objects.all()
    serializer_class = HasilUjianSerializer
    lookup_field = "id_hasil_ujian"


class PenilaianViewSet(viewsets.ModelViewSet):
    queryset = Penilaian.objects.all()
    serializer_class = PenilaianSerializer
    lookup_field = "id_penilaian"


class PengumumanViewSet(viewsets.ModelViewSet):
    queryset = Pengumuman.objects.all()
    serializer_class = PengumumanSerializer
    lookup_field = "id_pengumuman"


class DiskusiViewSet(viewsets.ModelViewSet):
    queryset = Diskusi.objects.all()
    serializer_class = DiskusiSerializer
    lookup_field = "id_diskusi"