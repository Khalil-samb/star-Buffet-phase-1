from django.urls import path
from .import views

urlpatterns = [
    path("contact/", views.Contact_traiteurs, name ="contact_traiteurs"),
    path("accueil/", views.accueil, name="accueil"),
    path("liste/", views.liste_traiteurs, name="liste_traiteurs"),
    path('traiteur/<int:pk>/', views.profil_traiteur, name='profil_traiteur'),
    path('', views.connexion, name='connexion'),     
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    path('inscription/', views.inscription, name='inscription')
]