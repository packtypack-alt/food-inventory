from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Product
from .forms import StockCountForm

def product_list(request):
    products = Product.objects.all()
    return render(request, 'inventory/product_list.html', {'products': products})


def test_views (request):
    return HttpResponse('Inventory is working')

def stock_count_create(request):
    if request.method == 'POST':
        form = StockCountForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = StockCountForm()
    return render(request, 'inventory/stock_count_form.html', {'form': form})