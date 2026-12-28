from rest_framework import serializers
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


class PenggunaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pengguna
        fields = "__all__"


class MataKuliahSerializer(serializers.ModelSerializer):
    class Meta:
        model = MataKuliah
        fields = "__all__"


class KelasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kelas
        fields = "__all__"


class PendaftaranKelasSerializer(serializers.ModelSerializer):
    class Meta:
        model = PendaftaranKelas
        fields = "__all__"


class MateriSerializer(serializers.ModelSerializer):
    class Meta:
        model = Materi
        fields = "__all__"


class TugasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tugas
        fields = "__all__"


class PengumpulanTugasSerializer(serializers.ModelSerializer):
    class Meta:
        model = PengumpulanTugas
        fields = "__all__"


class KuisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kuis
        fields = "__all__"


class HasilKuisSerializer(serializers.ModelSerializer):
    class Meta:
        model = HasilKuis
        fields = "__all__"


class UjianSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ujian
        fields = "__all__"


class HasilUjianSerializer(serializers.ModelSerializer):
    class Meta:
        model = HasilUjian
        fields = "__all__"


class PenilaianSerializer(serializers.ModelSerializer):
    class Meta:
        model = Penilaian
        fields = "__all__"


class PengumumanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pengumuman
        fields = "__all__"


class DiskusiSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diskusi
        fields = "__all__"