from django.contrib import admin
from .models import Mahasiswa, Mentor

@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ('npm', 'nama', 'fakultas', 'kelompok')
    list_filter = ('fakultas', 'kelompok')
    search_fields = ('npm', 'nama', 'fakultas')
    ordering = ('kelompok', 'nama')

@admin.register(Mentor)
class MentorAdmin(admin.ModelAdmin):
    list_display = ('nama', 'kelompok')
    list_filter = ('kelompok',)
    search_fields = ('nama',)
    ordering = ('kelompok',)