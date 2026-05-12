from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('entreprises/', views.liste_entreprises, name='liste_entreprises'),
    path('entreprises/ajouter/', views.ajouter_entreprise, name='ajouter_entreprise'),
    path('entreprises/modifier/<int:id>/', views.modifier_entreprise, name='modifier_entreprise'),
    path('entreprises/supprimer/<int:id>/', views.supprimer_entreprise, name='supprimer_entreprise'),
    path('employes/', views.liste_employes, name='liste_employes'),

    path('employes/ajouter/', views.ajouter_employe, name='ajouter_employe'),

    path('employes/modifier/<int:id>/', views.modifier_employe, name='modifier_employe'),

    path('employes/supprimer/<int:id>/', views.supprimer_employe, name='supprimer_employe'),
    
    path('clients/', views.liste_clients, name='liste_clients'),

    path('clients/ajouter/', views.ajouter_client, name='ajouter_client'),

    path('clients/modifier/<int:id>/', views.modifier_client, name='modifier_client'),

    path('clients/supprimer/<int:id>/', views.supprimer_client, name='supprimer_client'),
    
    path('produits/', views.liste_produits, name='liste_produits'),

    path('produits/ajouter/', views.ajouter_produit, name='ajouter_produit'),

    path('produits/modifier/<int:id>/', views.modifier_produit, name='modifier_produit'),

    path('produits/supprimer/<int:id>/', views.supprimer_produit, name='supprimer_produit'),
    
    path('factures/', views.liste_factures, name='liste_factures'),

    path('factures/ajouter/', views.ajouter_facture, name='ajouter_facture'),

    path('factures/supprimer/<int:id>/', views.supprimer_facture, name='supprimer_facture'),
    
    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),
    
    path('register/', views.register_view, name='register'),
    
    path('register/', views.register_view, name='register'),
   
    path('fournisseurs/', views.liste_fournisseurs, name='liste_fournisseurs'),
   
    path('fournisseurs/ajouter/', views.ajouter_fournisseur, name='ajouter_fournisseur'),
    
    path('fournisseurs/modifier/<int:id>/', views.modifier_fournisseur, name='modifier_fournisseur'),
    
    path('fournisseurs/supprimer/<int:id>/', views.supprimer_fournisseur, name='supprimer_fournisseur'),
    
    path(
    'depenses/',
    views.liste_depenses,
    name='liste_depenses'
),

path(
    'depenses/ajouter/',
    views.ajouter_depense,
    name='ajouter_depense'
),

path(
    'depenses/modifier/<int:id>/',
    views.modifier_depense,
    name='modifier_depense'
),

path(
    'depenses/supprimer/<int:id>/',
    views.supprimer_depense,
    name='supprimer_depense'
),
]