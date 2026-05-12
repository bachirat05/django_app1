from rest_framework import viewsets, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import status
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Produit
from .serializers import ProduitSerializer
from .forms import ProduitForm


#  VERSION 1 : API REST

class ProduitViewSet(viewsets.ModelViewSet):
 
    queryset = Produit.objects.all()
    serializer_class = ProduitSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nom', 'description']
    ordering_fields = ['nom', 'prix', 'stock', 'created_at']

    @action(detail=False, methods=['get'])
    def stats(self, request):
        qs = self.get_queryset()
        from django.db.models import Avg, Sum, Min, Max
        data = qs.aggregate(
            total=Sum('stock'),
            prix_moyen=Avg('prix'),
            prix_min=Min('prix'),
            prix_max=Max('prix'),
        )
        data['nombre_produits'] = qs.count()
        return Response(data)



#  VERSION 2 : APPLICATION GRAPHIQUE (HTML)

def produit_liste(request):
    q = request.GET.get('q', '')
    produits = Produit.objects.filter(nom__icontains=q) if q else Produit.objects.all()
    return render(request, 'produits/liste.html', {'produits': produits, 'q': q})

def produit_detail(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    return render(request, 'produits/detail.html', {'produit': produit})

def produit_creer(request):
    form = ProduitForm(request.POST or None)
    if form.is_valid():
        produit = form.save()
        messages.success(request, f'Produit « {produit.nom} » créé avec succès.')
        return redirect('produit-liste')
    return render(request, 'produits/formulaire.html', {'form': form, 'titre': 'Nouveau produit'})

def produit_modifier(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    form = ProduitForm(request.POST or None, instance=produit)
    if form.is_valid():
        form.save()
        messages.success(request, f'Produit « {produit.nom} » modifié.')
        return redirect('produit-liste')
    return render(request, 'produits/formulaire.html', {'form': form, 'titre': f'Modifier {produit.nom}'})

def produit_supprimer(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        nom = produit.nom
        produit.delete()
        messages.success(request, f'Produit « {nom} » supprimé.')
        return redirect('produit-liste')
    return render(request, 'produits/supprimer.html', {'produit': produit})