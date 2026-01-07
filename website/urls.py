from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),              # Landing Page
    path('about/', views.about, name='about'),            # About Page

    path('berita/', views.berita_list, name='berita_list'),          # List berita
    path('berita/tambah/', views.berita_create, name='berita_create'), # CREATE
    path('berita/<int:pk>/edit/', views.berita_update, name='berita_update'), # UPDATE
    path('berita/<int:pk>/hapus/', views.berita_delete, name='berita_delete'), # DELETE
    path('berita/<int:pk>/', views.berita_detail, name='berita_detail'), # READ (detail)
]

