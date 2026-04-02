from django.db import models

# Create your models here.
class Traiteur(models.Model):
    nom_complet = models.CharField(max_length=100)
    specialites = models.CharField(max_length=100)
    description = models.TextField()
    adresse = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    date_creation = models.DateTimeField(
        auto_now_add=True
    )
    telephone = models.CharField(max_length=20)
    est_actif = models.BooleanField(default=False)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    
     # ← Champs manquants utilisés dans le template
    annees_experience = models.IntegerField(default=0)
    verifie = models.BooleanField(default=False)
    note = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)

    
    
    def __str__(self):
        return f"{self.nom_complet} - {self.email}"
    
