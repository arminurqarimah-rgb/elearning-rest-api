from django.db import models


class Pengguna(models.Model):
    PERAN_CHOICES = [
        ("admin", "Admin"),
        ("pengajar", "Pengajar"),
        ("siswa", "Siswa"),
    ]

    id_pengguna = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=150)
    email = models.EmailField(max_length=150, unique=True)
    password = models.CharField(max_length=255)
    peran = models.CharField(max_length=20, choices=PERAN_CHOICES, default="siswa")

    def __str__(self):
        return f"{self.nama} ({self.peran})"


class MataKuliah(models.Model):
    id_mk = models.AutoField(primary_key=True)
    kode_mk = models.CharField(max_length=30, unique=True)
    nama_mk = models.CharField(max_length=150)
    sks = models.IntegerField()

    def __str__(self):
        return f"{self.kode_mk} - {self.nama_mk}"


class Kelas(models.Model):
    id_kelas = models.AutoField(primary_key=True)
    nama_kelas = models.CharField(max_length=150)
    deskripsi = models.TextField(blank=True, null=True)
    id_mk = models.ForeignKey(
        MataKuliah,
        on_delete=models.CASCADE,
        related_name="kelas",
        db_column="id_mk",
    )
    id_pengajar = models.ForeignKey(
        Pengguna,
        on_delete=models.CASCADE,
        related_name="kelas_diajar",
        db_column="id_pengajar",
    )

    def __str__(self):
        return self.nama_kelas


class PendaftaranKelas(models.Model):
    id_pendaftaran = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        related_name="pendaftaran",
        db_column="id_kelas",
    )
    id_siswa = models.ForeignKey(
        Pengguna,
        on_delete=models.CASCADE,
        related_name="pendaftaran_kelas",
        db_column="id_siswa",
    )
    tanggal_daftar = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.id_siswa.nama} -> {self.id_kelas.nama_kelas}"


class Materi(models.Model):
    id_materi = models.AutoField(primary_key=True)
    judul_materi = models.CharField(max_length=200)
    file_materi = models.CharField(max_length=255)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        related_name="materi",
        db_column="id_kelas",
    )

    def __str__(self):
        return self.judul_materi


class Tugas(models.Model):
    id_tugas = models.AutoField(primary_key=True)
    judul_tugas = models.CharField(max_length=200)
    tenggat_waktu = models.DateField()
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        related_name="tugas",
        db_column="id_kelas",
    )

    def __str__(self):
        return self.judul_tugas


class PengumpulanTugas(models.Model):
    id_pengumpulan = models.AutoField(primary_key=True)
    id_tugas = models.ForeignKey(
        Tugas,
        on_delete=models.CASCADE,
        related_name="pengumpulan",
        db_column="id_tugas",
    )
    id_siswa = models.ForeignKey(
        Pengguna,
        on_delete=models.CASCADE,
        related_name="pengumpulan_tugas",
        db_column="id_siswa",
    )
    file_jawaban = models.CharField(max_length=255)
    tanggal_kumpul = models.DateTimeField(auto_now_add=True)
    nilai_tugas = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return f"Tugas {self.id_tugas.judul_tugas} - {self.id_siswa.nama}"


class Kuis(models.Model):
    id_kuis = models.AutoField(primary_key=True)
    judul_kuis = models.CharField(max_length=200)
    durasi_menit = models.IntegerField()
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        related_name="kuis",
        db_column="id_kelas",
    )

    def __str__(self):
        return self.judul_kuis


class HasilKuis(models.Model):
    id_hasil_kuis = models.AutoField(primary_key=True)
    id_kuis = models.ForeignKey(
        Kuis,
        on_delete=models.CASCADE,
        related_name="hasil",
        db_column="id_kuis",
    )
    id_siswa = models.ForeignKey(
        Pengguna,
        on_delete=models.CASCADE,
        related_name="hasil_kuis",
        db_column="id_siswa",
    )
    skor_kuis = models.DecimalField(max_digits=5, decimal_places=2)
    waktu_selesai = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Kuis {self.id_kuis.judul_kuis} - {self.id_siswa.nama}"


class Ujian(models.Model):
    id_ujian = models.AutoField(primary_key=True)
    judul_ujian = models.CharField(max_length=200)
    jadwal_ujian = models.DateTimeField()
    durasi_menit = models.IntegerField()
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        related_name="ujian",
        db_column="id_kelas",
    )

    def __str__(self):
        return self.judul_ujian


class HasilUjian(models.Model):
    id_hasil_ujian = models.AutoField(primary_key=True)
    id_ujian = models.ForeignKey(
        Ujian,
        on_delete=models.CASCADE,
        related_name="hasil",
        db_column="id_ujian",
    )
    id_siswa = models.ForeignKey(
        Pengguna,
        on_delete=models.CASCADE,
        related_name="hasil_ujian",
        db_column="id_siswa",
    )
    skor_ujian = models.DecimalField(max_digits=5, decimal_places=2)
    waktu_selesai = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ujian {self.id_ujian.judul_ujian} - {self.id_siswa.nama}"


class Penilaian(models.Model):
    id_penilaian = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        related_name="penilaian",
        db_column="id_kelas",
    )
    id_siswa = models.ForeignKey(
        Pengguna,
        on_delete=models.CASCADE,
        related_name="penilaian_siswa",
        db_column="id_siswa",
    )
    nilai_akhir = models.DecimalField(max_digits=5, decimal_places=2)
    grade = models.CharField(max_length=5)

    def __str__(self):
        return f"{self.id_siswa.nama} - {self.id_kelas.nama_kelas} ({self.grade})"


class Pengumuman(models.Model):
    id_pengumuman = models.AutoField(primary_key=True)
    judul = models.CharField(max_length=200)
    isi = models.TextField()
    tanggal_posting = models.DateTimeField(auto_now_add=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        related_name="pengumuman",
        db_column="id_kelas",
    )
    id_pembuat = models.ForeignKey(
        Pengguna,
        on_delete=models.CASCADE,
        related_name="pengumuman_dibuat",
        db_column="id_pembuat",
    )

    def __str__(self):
        return self.judul


class Diskusi(models.Model):
    id_diskusi = models.AutoField(primary_key=True)
    judul_topik = models.CharField(max_length=200)
    pesan = models.TextField()
    waktu_kirim = models.DateTimeField(auto_now_add=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        related_name="diskusi",
        db_column="id_kelas",
    )
    id_pengguna = models.ForeignKey(
        Pengguna,
        on_delete=models.CASCADE,
        related_name="diskusi_pengguna",
        db_column="id_pengguna",
    )

    def __str__(self):
        return self.judul_topik