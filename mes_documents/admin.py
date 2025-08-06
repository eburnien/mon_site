# mes_documents/admin.py

from django.contrib import admin
# Assurez-vous d'importer tous les modèles
from .models import Document, ArticleDeBlog, Categorie

# Enregistre ton modèle Document
@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    # Ajoute 'categorie' à la liste des champs affichés
    list_display = ('titre', 'categorie', 'date_ajout')
    # Ajoute un filtre par catégorie
    list_filter = ('categorie', 'date_ajout')
    search_fields = ('titre', 'description')

# Enregistre ton nouveau modèle ArticleDeBlog
@admin.register(ArticleDeBlog)
class ArticleDeBlogAdmin(admin.ModelAdmin):
    list_display = ('titre', 'date_publication', 'est_publie')
    list_filter = ('est_publie', 'date_publication')
    search_fields = ('titre', 'contenu')
    prepopulated_fields = {'slug': ('titre',)}

# --- Enregistrement du nouveau modèle Categorie ---
@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('nom',)
    # Génère automatiquement le slug à partir du nom
    prepopulated_fields = {'slug': ('nom',)}