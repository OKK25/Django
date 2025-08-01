from django.contrib import admin
from .models import Kelompok

@admin.register(Kelompok)
class KelompokAdmin(admin.ModelAdmin):
    list_display = ('nomor', 'nama', 'get_jumlah_mahasiswa', 'get_mentor')
    list_filter = ('nomor',)
    search_fields = ('nomor', 'nama')
    
    def get_jumlah_mahasiswa(self, obj):
        return obj.get_mahasiswa().count()
    get_jumlah_mahasiswa.short_description = 'Jumlah Mahasiswa'
    
    def get_mentor(self, obj):
        mentor = obj.get_mentor()
        return mentor.nama if mentor else 'Tidak ada mentor'
    get_mentor.short_description = 'Mentor'