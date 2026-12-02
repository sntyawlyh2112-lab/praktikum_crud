from django.contrib import admin
from .models import Mahasiswa

@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ('nim', 'nama', 'email', 'jurusan', 'angkatan')
    search_fields = ('nim', 'nama', 'jurusan')
    list_filter = ('jurusan', 'angkatan')
