from django.shortcuts import render, get_object_or_404
from django.http import Http404
from core.models import Mahasiswa, Mentor

def cari_detail_kelompok_form(request):
    return render(request, 'kelompok/form-cari-detail-kelompok.html')

def detail_kelompok(request):
    npm = request.GET.get('npm')
    if not npm:
        return render(request, 'kelompok/view-detail-kelompok.html', {'details': None})
    
    try:
        mahasiswa = get_object_or_404(Mahasiswa, npm=npm)
        kelompok_number = mahasiswa.kelompok
        
        # Find mentor for this kelompok
        try:
            mentor = Mentor.objects.get(kelompok=kelompok_number)
        except Mentor.DoesNotExist:
            mentor = None
        
        # Find other mahasiswa in the same kelompok
        anggota_kelompok = Mahasiswa.objects.filter(
            kelompok=kelompok_number
        ).exclude(npm=npm)
        
        details = {
            'mahasiswa': mahasiswa,
            'mentor': mentor,
            'anggota_kelompok': anggota_kelompok,
            'nomor_kelompok': kelompok_number,
        }
        
        return render(request, 'kelompok/view-detail-kelompok.html', {'details': details})
        
    except Mahasiswa.DoesNotExist:
        return render(request, 'kelompok/view-detail-kelompok.html', {'details': None})