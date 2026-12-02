from django.db import models

class Mahasiswa(models.Model):

    PILIHAN_JURUSAN = [
        ('TI', 'Teknik Informatika'),
        ('SI', 'Sistem Informasi'),
        ('MI', 'Manajemen Informatika'),
        ('DKV', 'Desain Komunikasi Visual'),
        ('AK', 'Akuntansi'),
    ]

    nim = models.CharField('NIM', max_length=15, unique=True)
    nama = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    jurusan = models.CharField(
        max_length=50,
        choices=PILIHAN_JURUSAN
    )
    angkatan = models.PositiveIntegerField()
    alamat = models.TextField(blank=True)
    tanggal_lahir = models.DateField(blank=True, null=True)
    dibuat = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nama']
        verbose_name_plural = 'Mahasiswa'

    def __str__(self):
        return f'{self.nim} - {self.nama}'
