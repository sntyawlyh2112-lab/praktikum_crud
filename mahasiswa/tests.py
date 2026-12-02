from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Mahasiswa


class MahasiswaTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='tester',
            password='password123'
        )
        self.client.force_login(self.user)

        self.mahasiswa = Mahasiswa.objects.create(
            nim='001',
            nama='Budi',
            email='budi@gmail.com',
            jurusan='TI',
            angkatan=2024,
            alamat='Jl. Merdeka No. 10',
            tanggal_lahir='2004-05-10'
        )

    def test_daftar_tampil(self):
        response = self.client.get(reverse('daftar_mahasiswa'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Budi')

    def test_detail_tampil(self):
        response = self.client.get(
            reverse('detail_mahasiswa', args=[self.mahasiswa.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Jl. Merdeka No. 10')
        self.assertContains(response, '10-05-2004')

    def test_tambah(self):
        response = self.client.post(reverse('tambah_mahasiswa'), {
            'nim': '002',
            'nama': 'Siti',
            'email': 'siti@gmail.com',
            'jurusan': 'SI',
            'angkatan': 2024,
        })
        self.assertRedirects(response, reverse('daftar_mahasiswa'))
        self.assertTrue(Mahasiswa.objects.filter(nim='002').exists())

    def test_ubah(self):
        response = self.client.post(
            reverse('edit_mahasiswa', args=[self.mahasiswa.id]), {
                'nim': '001',
                'nama': 'Budi Baru',
                'email': 'budi@gmail.com',
                'jurusan': 'TI',
                'angkatan': 2024,
            }
        )
        self.assertRedirects(response, reverse('daftar_mahasiswa'))
        self.mahasiswa.refresh_from_db()
        self.assertEqual(self.mahasiswa.nama, 'Budi Baru')

    def test_hapus(self):
        response = self.client.post(
            reverse('hapus_mahasiswa', args=[self.mahasiswa.id])
        )
        self.assertRedirects(response, reverse('daftar_mahasiswa'))
        self.assertFalse(
            Mahasiswa.objects.filter(id=self.mahasiswa.id).exists()
        )
