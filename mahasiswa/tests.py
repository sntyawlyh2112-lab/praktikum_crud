from django.test import TestCase
from django.urls import reverse
from .models import Mahasiswa


class MahasiswaTestCase(TestCase):

    def setUp(self):
        self.mahasiswa = Mahasiswa.objects.create(
            nim='001',
            nama='Budi',
            email='budi@gmail.com',
            jurusan='Informatika',
            angkatan=2024
        )

    def test_daftar_tampil(self):
        response = self.client.get(reverse('daftar_mahasiswa'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Budi')

    def test_tambah(self):
        response = self.client.post(
            reverse('tambah_mahasiswa'),
            {
                'nim': '002',
                'nama': 'Siti',
                'email': 'siti@gmail.com',
                'jurusan': 'Sistem Informasi',
                'angkatan': 2024,
            }
        )

        self.assertRedirects(
            response,
            reverse('daftar_mahasiswa')
        )
        self.assertTrue(
            Mahasiswa.objects.filter(nim='002').exists()
        )

    def test_ubah(self):
        response = self.client.post(
            reverse('edit_mahasiswa', args=[self.mahasiswa.id]),
            {
                'nim': '001',
                'nama': 'Budi Baru',
                'email': 'budi@gmail.com',
                'jurusan': 'Informatika',
                'angkatan': 2024,
            }
        )

        self.assertRedirects(
            response,
            reverse('daftar_mahasiswa')
        )

        self.mahasiswa.refresh_from_db()
        self.assertEqual(self.mahasiswa.nama, 'Budi Baru')

    def test_hapus(self):
        response = self.client.post(
            reverse('hapus_mahasiswa', args=[self.mahasiswa.id])
        )

        self.assertRedirects(
            response,
            reverse('daftar_mahasiswa')
        )

        self.assertFalse(
            Mahasiswa.objects.filter(id=self.mahasiswa.id).exists()
        )
