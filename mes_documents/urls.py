# mes_documents/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # URL pour la page d'accueil
    path('', views.accueil, name='accueil'),

    # URLs pour les articles de blog
    path('blog/', views.liste_articles_blog, name='liste_articles_blog'),
    path('blog/<slug:slug>/', views.detail_article_blog, name='detail_article_blog'),

    # --- Nouvelle URL pour les documents ---
    path('documents/', views.liste_documents, name='liste_documents'),
    path('documents/<int:pk>/', views.document_protege, name='document_protege'),
    path('documents/telecharger/', views.telecharger_document, name='telecharger_document'),
]