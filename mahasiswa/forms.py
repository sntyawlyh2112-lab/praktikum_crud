from django import forms
from .models import Mahasiswa

class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = [
            'nim',
            'nama',
            'email',
            'jurusan',
            'angkatan',
            'alamat',
            'tanggal_lahir',
        ]

        widgets = {
            'nim': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan NIM'
            }),
            'nama': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan nama mahasiswa'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan email'
            }),
            'jurusan': forms.Select(attrs={
                'class': 'form-select'
            }),
            'angkatan': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan tahun angkatan'
            }),
            'alamat': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan alamat',
                'rows': 3
            }),
            'tanggal_lahir': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
