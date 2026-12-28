from django.db import models


class Pengguna(models.Model):
    id_pengguna = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    peran = models.CharField(max_length=50)

    def __str__(self):
        return self.nama


class Kelas(models.Model):
    id_kelas = models.AutoField(primary_key=True)
    nama_kelas = models.CharField(max_length=100)
    deskripsi = models.TextField()
    id_pengajar = models.ForeignKey(Pengguna, on_delete=models.CASCADE)

    def __str__(self):
        return self.nama_kelas


class Materi(models.Model):
    id_materi = models.AutoField(primary_key=True)
    judul_materi = models.CharField(max_length=100)
    file_materi = models.CharField(max_length=255)
    id_kelas = models.ForeignKey(Kelas, on_delete=models.CASCADE)

    def __str__(self):
        return self.judul_materi


class Tugas(models.Model):
    id_tugas = models.AutoField(primary_key=True)
    judul_tugas = models.CharField(max_length=100)
    tenggat_waktu = models.DateField()
    id_kelas = models.ForeignKey(Kelas, on_delete=models.CASCADE)

    def __str__(self):
        return self.judul_tugas