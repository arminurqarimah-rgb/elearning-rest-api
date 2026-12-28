from rest_framework import viewsets
from Belajar.models import Pengguna, Kelas, Materi, Tugas
from Pembelajaran_Online.serializers import (
    PenggunaSerializer,
    KelasSerializer,
    MateriSerializer,
    TugasSerializer,
)


class PenggunaViewSet(viewsets.ModelViewSet):
    queryset = Pengguna.objects.all()
    serializer_class = PenggunaSerializer


class KelasViewSet(viewsets.ModelViewSet):
    queryset = Kelas.objects.all()
    serializer_class = KelasSerializer
    lookup_field = "id_kelas"


class MateriViewSet(viewsets.ModelViewSet):
    queryset = Materi.objects.all()
    serializer_class = MateriSerializer


class TugasViewSet(viewsets.ModelViewSet):
    queryset = Tugas.objects.all()
    serializer_class = TugasSerializer