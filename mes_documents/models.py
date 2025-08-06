# mes_documents/models.py

from django.db import models
from django.utils import timezone
import os


# --- Nouveau modèle pour le blog ---
class ArticleDeBlog(models.Model):
    titre = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=200)
    contenu = models.TextField()
    date_publication = models.DateTimeField(default=timezone.now)
    est_publie = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date_publication']

    def __str__(self):
        return self.titre
    
class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, max_length=100)

    class Meta:
        verbose_name_plural = "Catégories"

    def __str__(self):
        return self.nom
    
class Document(models.Model):
    # Titre du document (champ texte court)
    titre = models.CharField(max_length=200, verbose_name="Titre du document")

    # Champ pour la protection par mot de passe
    mot_de_passe = models.CharField(max_length=50, blank=True, null=True, verbose_name="Mot de passe")

    # ... le reste du code du modèle Document ...
    categorie = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Catégorie")
    description = models.TextField(blank=True, null=True, verbose_name="Description")
    fichier = models.FileField(upload_to='documents/', verbose_name="Fichier")
    date_ajout = models.DateTimeField(auto_now_add=True, verbose_name="Date d'ajout")

    def get_filename(self):
        return os.path.basename(self.fichier.name)

    def __str__(self):
        return self.titre

    class Meta:
        verbose_name = "Document"
        verbose_name_plural = "Documents"
        ordering = ['-date_ajout']