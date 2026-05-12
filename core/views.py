from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Depense
from .forms import DepenseForm

from .forms import FournisseurForm
from django.contrib.auth.forms import UserCreationForm

from .models import (
    Entreprise,
    Employe,
    Partenaire,
    Produit,
    Facture,
    LigneFacture
)

from .forms import (
    EntrepriseForm,
    EmployeForm,
    ClientForm,
    ProduitForm,
    FactureForm,
    LigneFactureForm
)


# =========================
# DASHBOARD
# =========================

@login_required(login_url='login')
def dashboard(request):

    context = {
        'total_entreprises': Entreprise.objects.count(),
        'total_employes': Employe.objects.count(),
        'total_clients': Partenaire.objects.filter(
            type_partenaire='client'
        ).count(),
        'total_factures': Facture.objects.count(),
    }

    return render(request, 'core/dashboard.html', context)


# =========================
# ENTREPRISES
# =========================

@login_required(login_url='login')
def liste_entreprises(request):

    entreprises = Entreprise.objects.all()

    return render(request, 'core/entreprises.html', {
        'entreprises': entreprises
    })


@login_required(login_url='login')
def ajouter_entreprise(request):

    if request.method == 'POST':

        form = EntrepriseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('liste_entreprises')

    else:
        form = EntrepriseForm()

    return render(request, 'core/entreprise_form.html', {
        'form': form
    })


@login_required(login_url='login')
def modifier_entreprise(request, id):

    entreprise = get_object_or_404(Entreprise, id=id)

    if request.method == 'POST':

        form = EntrepriseForm(request.POST, instance=entreprise)

        if form.is_valid():
            form.save()
            return redirect('liste_entreprises')

    else:
        form = EntrepriseForm(instance=entreprise)

    return render(request, 'core/entreprise_form.html', {
        'form': form
    })


@login_required(login_url='login')
def supprimer_entreprise(request, id):

    entreprise = get_object_or_404(Entreprise, id=id)

    entreprise.delete()

    return redirect('liste_entreprises')


# =========================
# EMPLOYES
# =========================

@login_required(login_url='login')
def liste_employes(request):

    employes = Employe.objects.all()

    return render(request, 'core/employes.html', {
        'employes': employes
    })


@login_required(login_url='login')
def ajouter_employe(request):

    if request.method == 'POST':

        form = EmployeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('liste_employes')

    else:
        form = EmployeForm()

    return render(request, 'core/employe_form.html', {
        'form': form
    })


@login_required(login_url='login')
def modifier_employe(request, id):

    employe = get_object_or_404(Employe, id=id)

    if request.method == 'POST':

        form = EmployeForm(request.POST, instance=employe)

        if form.is_valid():
            form.save()
            return redirect('liste_employes')

    else:
        form = EmployeForm(instance=employe)

    return render(request, 'core/employe_form.html', {
        'form': form
    })


@login_required(login_url='login')
def supprimer_employe(request, id):

    employe = get_object_or_404(Employe, id=id)

    employe.delete()

    return redirect('liste_employes')


# =========================
# CLIENTS
# =========================

@login_required(login_url='login')
def liste_clients(request):

    clients = Partenaire.objects.filter(
        type_partenaire='client'
    )

    return render(request, 'core/clients.html', {
        'clients': clients
    })


@login_required(login_url='login')
def ajouter_client(request):

    if request.method == 'POST':

        form = ClientForm(request.POST)

        if form.is_valid():

            client = form.save(commit=False)

            client.type_partenaire = 'client'

            client.save()

            return redirect('liste_clients')

    else:
        form = ClientForm()

    return render(request, 'core/client_form.html', {
        'form': form
    })


@login_required(login_url='login')
def modifier_client(request, id):

    client = get_object_or_404(Partenaire, id=id)

    if request.method == 'POST':

        form = ClientForm(request.POST, instance=client)

        if form.is_valid():

            client = form.save(commit=False)

            client.type_partenaire = 'client'

            client.save()

            return redirect('liste_clients')

    else:
        form = ClientForm(instance=client)

    return render(request, 'core/client_form.html', {
        'form': form
    })


@login_required(login_url='login')
def supprimer_client(request, id):

    client = get_object_or_404(Partenaire, id=id)

    client.delete()

    return redirect('liste_clients')


# =========================
# PRODUITS
# =========================

@login_required(login_url='login')
def liste_produits(request):

    produits = Produit.objects.all()

    return render(request, 'core/produits.html', {
        'produits': produits
    })


@login_required(login_url='login')
def ajouter_produit(request):

    if request.method == 'POST':

        form = ProduitForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('liste_produits')

    else:
        form = ProduitForm()

    return render(request, 'core/produit_form.html', {
        'form': form
    })


@login_required(login_url='login')
def modifier_produit(request, id):

    produit = get_object_or_404(Produit, id=id)

    if request.method == 'POST':

        form = ProduitForm(request.POST, instance=produit)

        if form.is_valid():
            form.save()
            return redirect('liste_produits')

    else:
        form = ProduitForm(instance=produit)

    return render(request, 'core/produit_form.html', {
        'form': form
    })


@login_required(login_url='login')
def supprimer_produit(request, id):

    produit = get_object_or_404(Produit, id=id)

    produit.delete()

    return redirect('liste_produits')


# =========================
# FACTURES
# =========================

@login_required(login_url='login')
def liste_factures(request):

    factures = Facture.objects.all()

    return render(request, 'core/factures.html', {
        'factures': factures
    })


@login_required(login_url='login')
def ajouter_facture(request):

    if request.method == 'POST':

        facture_form = FactureForm(request.POST)
        ligne_form = LigneFactureForm(request.POST)

        if facture_form.is_valid() and ligne_form.is_valid():

            facture = facture_form.save()

            ligne = ligne_form.save(commit=False)
            ligne.facture = facture
            ligne.save()

            facture.calculer_total()

            return redirect('liste_factures')

    else:

        facture_form = FactureForm()
        ligne_form = LigneFactureForm()

    return render(request, 'core/facture_form.html', {
        'facture_form': facture_form,
        'ligne_form': ligne_form
    })


@login_required(login_url='login')
def supprimer_facture(request, id):

    facture = get_object_or_404(Facture, id=id)

    facture.delete()

    return redirect('liste_factures')


# =========================
# AUTHENTIFICATION
# =========================

def login_view(request):

    # ila deja connecté ydir redirect dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('dashboard')

    else:

        form = AuthenticationForm()

    return render(request, 'core/login.html', {
        'form': form
    })


def logout_view(request):

    logout(request)

    return redirect('login')

def register_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('dashboard')

    else:

        form = UserCreationForm()

    return render(request, 'core/register.html', {
        'form': form
    })
    
def register_view(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('dashboard')

    else:

        form = UserCreationForm()

    return render(request, 'core/register.html', {'form': form})

@login_required(login_url='login')
def liste_fournisseurs(request):

    fournisseurs = Partenaire.objects.filter(
        type_partenaire='fournisseur'
    )

    return render(request, 'core/fournisseurs.html', {
        'fournisseurs': fournisseurs
    })


@login_required(login_url='login')
def ajouter_fournisseur(request):

    if request.method == 'POST':

        form = FournisseurForm(request.POST)

        if form.is_valid():

            fournisseur = form.save(commit=False)
            fournisseur.type_partenaire = 'fournisseur'
            fournisseur.save()

            return redirect('liste_fournisseurs')

    else:
        form = FournisseurForm()

    return render(request, 'core/fournisseur_form.html', {
        'form': form
    })


@login_required(login_url='login')
def modifier_fournisseur(request, id):

    fournisseur = get_object_or_404(Partenaire, id=id)

    if request.method == 'POST':

        form = FournisseurForm(request.POST, instance=fournisseur)

        if form.is_valid():

            fournisseur = form.save(commit=False)
            fournisseur.type_partenaire = 'fournisseur'
            fournisseur.save()

            return redirect('liste_fournisseurs')

    else:
        form = FournisseurForm(instance=fournisseur)

    return render(request, 'core/fournisseur_form.html', {
        'form': form
    })


@login_required(login_url='login')
def supprimer_fournisseur(request, id):

    fournisseur = get_object_or_404(Partenaire, id=id)

    fournisseur.delete()

    return redirect('liste_fournisseurs')

@login_required
def liste_depenses(request):

    depenses = Depense.objects.all().order_by('-id')

    context = {
        'depenses': depenses
    }

    return render(request, 'core/depenses.html', context)


@login_required
def ajouter_depense(request):

    if request.method == 'POST':

        form = DepenseForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('liste_depenses')

    else:

        form = DepenseForm()

    context = {
        'form': form
    }

    return render(request, 'core/depense_form.html', context)


@login_required
def modifier_depense(request, id):

    depense = Depense.objects.get(id=id)

    if request.method == 'POST':

        form = DepenseForm(
            request.POST,
            instance=depense
        )

        if form.is_valid():

            form.save()

            return redirect('liste_depenses')

    else:

        form = DepenseForm(instance=depense)

    context = {
        'form': form
    }

    return render(request, 'core/depense_form.html', context)


@login_required
def supprimer_depense(request, id):

    depense = Depense.objects.get(id=id)

    depense.delete()

    return redirect('liste_depenses')