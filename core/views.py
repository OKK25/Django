from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import messages
from .models import Mahasiswa, Mentor
from kelompok.models import Kelompok

def home(request):
    total_mahasiswa = Mahasiswa.objects.count()
    total_mentor = Mentor.objects.count()
    total_kelompok = Kelompok.objects.count()
    
    context = {
        'total_mahasiswa': total_mahasiswa,
        'total_mentor': total_mentor,
        'total_kelompok': total_kelompok,
    }
    return render(request, 'core/index.html', context)

def about(request):
    return render(request, 'core/about.html')

def lirik_lagu(request):
    return render(request, 'core/lirik-lagu.html')

def helpdesk(request):
    return render(request, 'core/helpdesk.html')

def helpdesk_ganjil(request):
    return render(request, 'core/helpdesk-ganjil.html')

def helpdesk_genap(request):
    return render(request, 'core/helpdesk-genap.html')