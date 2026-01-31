from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from .models import Product, Category


@login_required
def product_list(request):
    """List all products"""
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    
    products = Product.objects.filter(is_active=True).select_related('category')
    
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(barcode__icontains=query) |
            Q(sku__icontains=query) |
            Q(description__icontains=query)
        )
    
    if category_id:
        products = products.filter(category_id=category_id)
    
    categories = Category.objects.filter(is_active=True)
    
    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories,
        'query': query,
        'selected_category': category_id
    })


@login_required
def product_create(request):
    """Create a new product"""
    if request.method == 'POST':
        product = Product.objects.create(
            name=request.POST.get('name'),
            description=request.POST.get('description'),
            barcode=request.POST.get('barcode'),
            sku=request.POST.get('sku'),
            category_id=request.POST.get('category') or None,
            price=request.POST.get('price'),
            cost=request.POST.get('cost', 0),
            stock=request.POST.get('stock', 0),
            min_stock=request.POST.get('min_stock', 5)
        )
        
        if request.FILES.get('image'):
            product.image = request.FILES['image']
            product.save()
        
        messages.success(request, f'Producto {product.name} creado exitosamente.')
        return redirect('products:list')
    
    categories = Category.objects.filter(is_active=True)
    return render(request, 'products/product_form.html', {
        'categories': categories
    })


@login_required
def product_edit(request, pk):
    """Edit an existing product"""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.barcode = request.POST.get('barcode')
        product.sku = request.POST.get('sku')
        product.category_id = request.POST.get('category') or None
        product.price = request.POST.get('price')
        product.cost = request.POST.get('cost', 0)
        product.stock = request.POST.get('stock', 0)
        product.min_stock = request.POST.get('min_stock', 5)
        
        if request.FILES.get('image'):
            product.image = request.FILES['image']
        
        product.save()
        
        messages.success(request, f'Producto {product.name} actualizado exitosamente.')
        return redirect('products:list')
    
    categories = Category.objects.filter(is_active=True)
    return render(request, 'products/product_form.html', {
        'product': product,
        'categories': categories
    })


@login_required
def product_delete(request, pk):
    """Delete a product (soft delete)"""
    product = get_object_or_404(Product, pk=pk)
    product.is_active = False
    product.save()
    messages.success(request, f'Producto {product.name} eliminado exitosamente.')
    return redirect('products:list')


@login_required
def product_search_barcode(request):
    """Search product by barcode (AJAX endpoint)"""
    barcode = request.GET.get('barcode', '')
    
    try:
        product = Product.objects.get(barcode=barcode, is_active=True)
        return JsonResponse({
            'success': True,
            'product': {
                'id': product.id,
                'name': product.name,
                'barcode': product.barcode,
                'price': str(product.price),
                'stock': product.stock,
                'image': product.image.url if product.image else None
            }
        })
    except Product.DoesNotExist:
        return JsonResponse({
            'success': False,
            'message': 'Producto no encontrado'
        })
