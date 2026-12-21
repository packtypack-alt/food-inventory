from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Product, Location, StockCount
from .forms import StockCountForm
from django.contrib.auth.decorators import login_required

@login_required
def product_list(request):
    products = Product.objects.all()
    return render(request, 'inventory/product_list.html', {'products': products})

@login_required
def test_views (request):
    return HttpResponse('Inventory is working')

@login_required
def stock_count_create(request):
    if request.method == 'POST':
        form = StockCountForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = StockCountForm()
    return render(request, 'inventory/stock_count_form.html', {'form': form})

@login_required
def stock_overview(request):
    rows = []
    for location in Location.objects.all():
        for product in Product.objects.all():
            last = StockCount.objects.filter(product=product, location=location).order_by('-counted_at').first()
            if last is None:
                low = False
            else:
                low = last.quantity < product.min_quantity
            rows.append({'location': location, 'product': product, 'last': last, 'low': low})
    return render(request, 'inventory/stock_overview.html', {'rows': rows})     