from django.urls import path
from . import views

urlpatterns = [
    path('', views.daftar_mahasiswa, name='daftar_mahasiswa'),
    path('detail/<int:id>/', views.detail_mahasiswa, name='detail_mahasiswa'),
    path('tambah/', views.tambah_mahasiswa, name='tambah_mahasiswa'),
    path('edit/<int:id>/', views.edit_mahasiswa, name='edit_mahasiswa'),
    path('hapus/<int:id>/', views.hapus_mahasiswa, name='hapus_mahasiswa'),
    path('export-csv/', views.export_csv, name='export_csv'),
]
