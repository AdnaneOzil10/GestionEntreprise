from django.contrib import admin
from .models import LigneFacture

# Register your models here.

from .models import Entreprise, Departement, Employe, Partenaire, Produit, Facture, Depense


admin.site.register(Entreprise)
admin.site.register(Departement)
admin.site.register(Employe)
admin.site.register(Partenaire)
admin.site.register(Produit)
admin.site.register(Facture)
admin.site.register(Depense)
admin.site.register(LigneFacture)