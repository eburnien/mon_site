# mes_documents/views.py
from django.shortcuts import  redirect
from django.urls import reverse
from .forms import DocumentForm 
# ... les autres imports existants ...
from django.shortcuts import render, get_object_or_404
from .models import ArticleDeBlog, Document
from django.utils import timezone
from django.db.models import Q # Importe Q pour les requêtes complexes
from .models import Document, Categorie

def accueil(request):
    return render(request, 'mes_documents/accueil.html', {})

def liste_articles_blog(request):
    articles = ArticleDeBlog.objects.filter(
        est_publie=True,
        date_publication__lte=timezone.now()
    ).order_by('-date_publication')
    return render(request, 'mes_documents/liste_articles_blog.html', {'articles': articles})

def detail_article_blog(request, slug):
    article = get_object_or_404(
        ArticleDeBlog,
        slug=slug,
        est_publie=True,
        date_publication__lte=timezone.now()
    )
    return render(request, 'mes_documents/detail_article_blog.html', {'article': article})

# --- Nouvelle vue pour les documents ---
from .models import Document

def liste_documents(request):
    query = request.GET.get('q')
    documents = Document.objects.all().order_by('-date_ajout')
    
    # Récupère le slug de la catégorie depuis l'URL
    categorie_slug = request.GET.get('categorie')
    
    if categorie_slug:
        # Filtre les documents par catégorie
        documents = documents.filter(categorie__slug=categorie_slug)
        
    if query:
        # Recherche les documents dont le titre ou la description contient le terme
        documents = documents.filter(
            Q(titre__icontains=query) | Q(description__icontains=query)
        )
    
    # Récupère toutes les catégories pour les afficher dans la navigation
    categories = Categorie.objects.all()

    return render(request, 'mes_documents/liste_documents.html', {
        'documents': documents, 
        'query': query,
        'categories': categories,
        'categorie_selectionnee': categorie_slug,
    })

def document_protege(request, pk):
    document = get_object_or_404(Document, pk=pk)
    
    # Si le document n'a pas de mot de passe, on redirige directement vers le fichier
    if not document.mot_de_passe:
        return redirect(document.fichier.url)
    
    # Gère la soumission du formulaire
    if request.method == 'POST':
        mot_de_passe_soumis = request.POST.get('mot_de_passe')
        if mot_de_passe_soumis == document.mot_de_passe:
            # Si le mot de passe est correct, on redirige vers le fichier
            return redirect(document.fichier.url)
        else:
            # Sinon, on affiche un message d'erreur
            erreur = "Mot de passe incorrect."
            return render(request, 'mes_documents/verifier_mot_de_passe.html', {'document': document, 'erreur': erreur})
    
    # Affiche le formulaire de mot de passe
    return render(request, 'mes_documents/verifier_mot_de_passe.html', {'document': document})

def telecharger_document(request):
    if request.method == 'POST':
        # Si la méthode est POST, le formulaire est soumis
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            # Si le formulaire est valide, on le sauvegarde
            form.save()
            return redirect('liste_documents') # Redirige vers la liste des documents
    else:
        # Si la méthode est GET, on affiche un formulaire vide
        form = DocumentForm()
        
    return render(request, 'mes_documents/telecharger_document.html', {'form': form})