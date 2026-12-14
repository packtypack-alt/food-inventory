from django.shortcuts import render
from django.http import HttpResponse
from .models import Product

def product_list(request):
    products = Product.objects.all()
    return render(request, 'inventory/product_list.html', {'products': products})

def test_views (request):
    return HttpResponse('Inventory is working')