# mes_documents/forms.py

from django import forms
from .models import Document

class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['titre', 'description', 'categorie', 'fichier']
        labels = {
            'titre': 'Titre du document',
            'description': 'Description (facultatif)',
            'categorie': 'Catégorie',
            'fichier': 'Sélectionner un fichier',
        }