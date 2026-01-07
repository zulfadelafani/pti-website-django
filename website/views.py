from django.shortcuts import render, redirect, get_object_or_404
from .models import Berita
from .forms import BeritaForm


def landing(request):
    return render(request, 'landing.html')


def about(request):
    return render(request, 'about.html')


def berita_list(request):
    berita = Berita.objects.all()
    return render(request, 'berita_list.html', {'berita': berita})


def berita_detail(request, pk):
    berita = get_object_or_404(Berita, pk=pk)
    return render(request, 'berita_detail.html', {'berita': berita})


def berita_create(request):
    if request.method == 'POST':
        form = BeritaForm(request.POST, request.FILES)  # ⬅️ PENTING
        if form.is_valid():
            form.save()
            return redirect('berita_list')
    else:
        form = BeritaForm()

    return render(request, 'berita_form.html', {'form': form})


def berita_update(request, pk):
    berita = get_object_or_404(Berita, pk=pk)

    if request.method == 'POST':
        form = BeritaForm(request.POST, request.FILES, instance=berita)  # ⬅️ PENTING
        if form.is_valid():
            form.save()
            return redirect('berita_list')
    else:
        form = BeritaForm(instance=berita)

    return render(request, 'berita_form.html', {'form': form})


def berita_delete(request, pk):
    berita = get_object_or_404(Berita, pk=pk)

    if request.method == 'POST':
        berita.delete()
        return redirect('berita_list')

    return render(request, 'berita_confirm_delete.html', {'berita': berita})
