from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('lirik-lagu/', views.lirik_lagu, name='lirik_lagu'),
    path('helpdesk/', views.helpdesk, name='helpdesk'),
    path('helpdesk/ganjil/', views.helpdesk_ganjil, name='helpdesk_ganjil'),
    path('helpdesk/genap/', views.helpdesk_genap, name='helpdesk_genap'),
]