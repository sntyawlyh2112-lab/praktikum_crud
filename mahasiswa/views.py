from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Mahasiswa
from .forms import MahasiswaForm


def daftar_mahasiswa(request):
    q = request.GET.get('q', '').strip()

    data_mahasiswa = Mahasiswa.objects.all()

    if q:
        data_mahasiswa = data_mahasiswa.filter(
            Q(nama__icontains=q) |
            Q(nim__icontains=q) |
            Q(jurusan__icontains=q)
        )

    paginator = Paginator(data_mahasiswa, 10)
    halaman = paginator.get_page(request.GET.get('page'))

    return render(request, 'mahasiswa/daftar.html', {
        'data_mahasiswa': halaman,
        'q': q
    })


def tambah_mahasiswa(request):
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('daftar_mahasiswa')
    else:
        form = MahasiswaForm()

    return render(request, 'mahasiswa/form.html', {
        'form': form
    })


def edit_mahasiswa(request, id):
    mahasiswa = get_object_or_404(Mahasiswa, id=id)

    if request.method == 'POST':
        form = MahasiswaForm(request.POST, instance=mahasiswa)
        if form.is_valid():
            form.save()
            return redirect('daftar_mahasiswa')
    else:
        form = MahasiswaForm(instance=mahasiswa)

    return render(request, 'mahasiswa/edit.html', {
        'form': form,
        'mahasiswa': mahasiswa
    })


def hapus_mahasiswa(request, id):
    mahasiswa = get_object_or_404(Mahasiswa, id=id)

    if request.method == 'POST':
        mahasiswa.delete()
        return redirect('daftar_mahasiswa')

    return render(request, 'mahasiswa/hapus.html', {
        'mahasiswa': mahasiswa
    })
