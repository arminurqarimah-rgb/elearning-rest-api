from rest_framework import serializers
from Belajar.models import Pengguna, Kelas, Materi, Tugas


class PenggunaSerializer(serializers.ModelSerializer):

  class Meta:
    model = Pengguna
    fields = "__all__"


class KelasSerializer(serializers.ModelSerializer):

  class Meta:
    model = Kelas
    fields = "__all__"


class MateriSerializer(serializers.ModelSerializer):

  class Meta:
    model = Materi
    fields = "__all__"


class TugasSerializer(serializers.ModelSerializer):

  class Meta:
    model = Tugas
    fields = "__all__"