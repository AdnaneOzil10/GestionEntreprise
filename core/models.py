from django.db import models


class Entreprise(models.Model):
    nom = models.CharField(max_length=150)
    adresse = models.TextField(blank=True, null=True)
    telephone = models.CharField(max_length=30, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    ice = models.CharField(max_length=50, blank=True, null=True)
    secteur = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.nom


class Departement(models.Model):
    entreprise = models.ForeignKey(Entreprise, on_delete=models.CASCADE)
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nom


class Employe(models.Model):
    entreprise = models.ForeignKey(Entreprise, on_delete=models.CASCADE)

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)

    telephone = models.CharField(max_length=20)
    email = models.EmailField()

    poste = models.CharField(max_length=100)

    salaire = models.DecimalField(max_digits=10, decimal_places=2)

    date_embauche = models.DateField()

    def __str__(self):
        return f"{self.nom} {self.prenom}"

class Partenaire(models.Model):

    TYPE_CHOICES = [
        ('client', 'Client'),
        ('fournisseur', 'Fournisseur'),
    ]

    entreprise = models.ForeignKey(
        Entreprise,
        on_delete=models.CASCADE
    )

    nom = models.CharField(max_length=150)

    telephone = models.CharField(max_length=20)

    email = models.EmailField()

    adresse = models.TextField()

    type_partenaire = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES
    )

    def __str__(self):
        return self.nom


class Produit(models.Model):

    entreprise = models.ForeignKey(
        Entreprise,
        on_delete=models.CASCADE
    )

    nom = models.CharField(max_length=150)

    description = models.TextField()

    prix = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    quantite_stock = models.IntegerField(default=0)

    def __str__(self):
        return self.nom


class Facture(models.Model):

    STATUT_CHOICES = [
        ('payee', 'Payée'),
        ('non_payee', 'Non Payée'),
    ]

    entreprise = models.ForeignKey(
        Entreprise,
        on_delete=models.CASCADE
    )

    client = models.ForeignKey(
        Partenaire,
        on_delete=models.CASCADE
    )

    date_facture = models.DateField(auto_now_add=True)

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='non_payee'
    )

    total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    def calculer_total(self):

        lignes = self.lignefacture_set.all()

        total = sum(ligne.total for ligne in lignes)

        self.total = total

        self.save()

    def __str__(self):
        return f"Facture #{self.id}"
    
@property
def total_ht(self):
    return sum(ligne.sous_total() for ligne in self.lignefacture_set.all())

@property
def tva(self):
    return self.total_ht * 0.2

@property
def total_ttc(self):
    return self.total_ht + self.tva


class Depense(models.Model):
    entreprise = models.ForeignKey(Entreprise, on_delete=models.CASCADE)
    libelle = models.CharField(max_length=150)
    categorie = models.CharField(max_length=100)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_depense = models.DateField()

    def __str__(self):
        return self.libelle
    
    
class LigneFacture(models.Model):

    facture = models.ForeignKey(
        'Facture',
        on_delete=models.CASCADE
    )

    produit = models.ForeignKey(
        Produit,
        on_delete=models.CASCADE
    )

    quantite = models.IntegerField(default=1)

    prix_unitaire = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    total = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def save(self, *args, **kwargs):

        self.prix_unitaire = self.produit.prix

        self.total = self.quantite * self.prix_unitaire

        super().save(*args, **kwargs)

def __str__(self):
        return f"{self.facture} - {self.produit}"
    
def sous_total(self):
    return self.quantite * self.prix_unitaire
    
class Depense(models.Model):

    STATUT_CHOICES = [
        ('payee', 'Payée'),
        ('en_cours', 'En cours'),
        ('rejetee', 'Rejetée'),
    ]

    CATEGORIE_CHOICES = [
        ('loyer', 'Loyer'),
        ('salaire', 'Salaire'),
        ('materiel', 'Matériel'),
        ('service', 'Service'),
        ('transport', 'Transport'),
        ('autre', 'Autre'),
    ]

    entreprise = models.ForeignKey(
        Entreprise,
        on_delete=models.CASCADE
    )

    categorie = models.CharField(
        max_length=50,
        choices=CATEGORIE_CHOICES
    )

    description = models.TextField()

    montant = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    date_depense = models.DateField()

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='en_cours'
    )

    def __str__(self):
        return f"{self.categorie} - {self.montant} MAD"