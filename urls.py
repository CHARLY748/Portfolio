from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),          # Accueil
    path('about/', views.about, name='about'),  # À propos
    path('skills/', views.skills, name='skills'),  # Compétences
    path('projects/', views.projects, name='projects'),  # Projets
    path('contact/', views.contact, name='contact'),  # Contact
]
