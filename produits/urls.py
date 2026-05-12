from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Routeur API REST
router = DefaultRouter()
router.register(r'produits', views.ProduitViewSet, basename='produit')

urlpatterns = [
    # --- API REST ---
    path('api/', include(router.urls)),

    # --- Interface graphique ---
    path('produits/',            views.produit_liste,     name='produit-liste'),
    path('produits/<int:pk>/',   views.produit_detail,    name='produit-detail'),
    path('produits/creer/',      views.produit_creer,     name='produit-creer'),
    path('produits/<int:pk>/modifier/',   views.produit_modifier,   name='produit-modifier'),
    path('produits/<int:pk>/supprimer/',  views.produit_supprimer,  name='produit-supprimer'),
]