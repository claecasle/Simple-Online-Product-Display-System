from django.shortcuts import render
from .models import Product

def product_list(request):
    all_products = Product.objects.all()   # retrieve all products
    return render(request, 'products/product_list.html', {'products': all_products})