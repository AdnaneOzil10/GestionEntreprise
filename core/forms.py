from django import forms
from .models import Entreprise, Employe, Partenaire , Produit , Facture , LigneFacture


class EntrepriseForm(forms.ModelForm):

    class Meta:
        model = Entreprise
        fields = [
            'nom',
            'adresse',
            'telephone',
            'email',
            'ice',
            'secteur'
        ]

        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'adresse': forms.Textarea(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'ice': forms.TextInput(attrs={'class': 'form-control'}),
            'secteur': forms.TextInput(attrs={'class': 'form-control'}),
        }


class EmployeForm(forms.ModelForm):

    class Meta:
        model = Employe
        fields = [
            'entreprise',
            'nom',
            'prenom',
            'telephone',
            'email',
            'poste',
            'salaire',
            'date_embauche'
        ]

        widgets = {
            'entreprise': forms.Select(attrs={'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'poste': forms.TextInput(attrs={'class': 'form-control'}),
            'salaire': forms.NumberInput(attrs={'class': 'form-control'}),
            'date_embauche': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }


class ClientForm(forms.ModelForm):

    class Meta:
        model = Partenaire
        fields = [
            'entreprise',
            'nom',
            'telephone',
            'email',
            'adresse',
        ]

        widgets = {
            'entreprise': forms.Select(attrs={'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'adresse': forms.Textarea(attrs={'class': 'form-control'}),
        }
        
class ProduitForm(forms.ModelForm):

    class Meta:
        model = Produit

        fields = [
            'entreprise',
            'nom',
            'description',
            'prix',
            'quantite_stock'
        ]

        widgets = {
            'entreprise': forms.Select(attrs={'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'prix': forms.NumberInput(attrs={'class': 'form-control'}),
            'quantite_stock': forms.NumberInput(attrs={'class': 'form-control'}),
        }
        
class FactureForm(forms.ModelForm):

    class Meta:
        model = Facture

        fields = [
            'entreprise',
            'client',
            'statut'
        ]

        widgets = {
            'entreprise': forms.Select(attrs={'class': 'form-control'}),
            'client': forms.Select(attrs={'class': 'form-control'}),
            'statut': forms.Select(attrs={'class': 'form-control'}),
        }


class LigneFactureForm(forms.ModelForm):

    class Meta:
        model = LigneFacture

        fields = [
            'produit',
            'quantite'
        ]

        widgets = {
            'produit': forms.Select(attrs={'class': 'form-control'}),
            'quantite': forms.NumberInput(attrs={'class': 'form-control'}),
        }
        
    
class FournisseurForm(forms.ModelForm):

    class Meta:
        model = Partenaire

        fields = [
            'entreprise',
            'nom',
            'telephone',
            'email',
            'adresse',
        ]

        widgets = {
            'entreprise': forms.Select(attrs={'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'adresse': forms.Textarea(attrs={'class': 'form-control'}),
        }
        
from .models import Depense

class DepenseForm(forms.ModelForm):

    class Meta:
        model = Depense

        fields = [
            'categorie',
            'description',
            'montant',
            'date_depense',
            'statut',
            'entreprise'
        ]

        widgets = {

            'categorie': forms.Select(),

            'description': forms.Textarea(attrs={
                'placeholder': 'Description de la dépense'
            }),

            'montant': forms.NumberInput(attrs={
                'placeholder': '0.00'
            }),

            'date_depense': forms.DateInput(attrs={
                'type': 'date'
            }),

            'statut': forms.Select(),

            'entreprise': forms.Select(),

        }