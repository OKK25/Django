from django.urls import path
from . import views

app_name = 'merch'

urlpatterns = [
    path('', views.merch_page, name='merch_page'),
    path('order/', views.process_order, name='process_order'),
]