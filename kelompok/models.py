from django.db import models
from core.models import Mahasiswa, Mentor

class Kelompok(models.Model):
    nomor = models.IntegerField(unique=True)
    nama = models.CharField(max_length=100, blank=True, null=True)
    
    class Meta:
        db_table = 'kelompok'
        verbose_name = 'Kelompok'
        verbose_name_plural = 'Kelompok'
    
    def __str__(self):
        return f"Kelompok {self.nomor}"
    
    def get_mahasiswa(self):
        return Mahasiswa.objects.filter(kelompok=self.nomor)
    
    def get_mentor(self):
        try:
            return Mentor.objects.get(kelompok=self.nomor)
        except Mentor.DoesNotExist:
            return None