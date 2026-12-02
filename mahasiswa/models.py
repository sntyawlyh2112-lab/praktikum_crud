from django.db import models

class Mahasiswa(models.Model):
    nim = models.CharField('NIM', max_length=15, unique=True)
    nama = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    jurusan = models.CharField(max_length=50)
    angkatan = models.PositiveIntegerField()
    dibuat = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nama']
        verbose_name_plural = 'Mahasiswa'

    def __str__(self):
        return f'{self.nim} - {self.nama}'
