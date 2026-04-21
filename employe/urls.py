from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('', list_employes, name="liste_employes"),
    path('ajouter/', ajouter_employe, name="ajouter_employe"),
    path('modifier/<int:id>', modifier_employe, name="modifier_employe"),
    path('supprimer/<int:id>', supprimer_employe, name="supprimer_employe"),
]
