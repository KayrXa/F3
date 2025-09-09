from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('akce/', views.akce_list, name='akce_list'),
    path('akce/<int:id>/', views.akce_detail, name='akce_detail'),
    path('profil/', views.profil, name='profil'),
    path('galerie/', views.galerie, name='galerie'),
]
