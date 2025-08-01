from django.db import models

class Mahasiswa(models.Model):
    npm = models.CharField(max_length=20, primary_key=True)
    nama = models.CharField(max_length=255)
    fakultas = models.CharField(max_length=100)
    kelompok = models.IntegerField()
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=255)
    
    class Meta:
        db_table = 'mahasiswa'
        verbose_name = 'Mahasiswa'
        verbose_name_plural = 'Mahasiswa'
    
    def __str__(self):
        return f"{self.nama} ({self.npm})"

class Mentor(models.Model):
    nama = models.CharField(max_length=255)
    kelompok = models.IntegerField(unique=True)
    
    class Meta:
        db_table = 'mentor'
        verbose_name = 'Mentor'
        verbose_name_plural = 'Mentor'
    
    def __str__(self):
        return f"{self.nama} - Kelompok {self.kelompok}"