from django.urls import path
from . import views

app_name = 'kelompok'

urlpatterns = [
    path('cari-detail-kelompok/', views.cari_detail_kelompok_form, name='cari_detail_kelompok_form'),
    path('detail-kelompok/', views.detail_kelompok, name='detail_kelompok'),
]