from django import forms
from .models import Mahasiswa

class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['nim', 'nama', 'email', 'jurusan', 'angkatan']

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
            'jurusan': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan jurusan'
            }),
            'angkatan': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan tahun angkatan'
            }),
        }
