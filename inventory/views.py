from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, F
from products.models import Product
from .models import InventoryMovement


@login_required
def inventory_list(request):
    """List inventory movements"""
    query = request.GET.get('q', '')
    movement_type = request.GET.get('type', '')
    
    movements = InventoryMovement.objects.select_related('product', 'user')
    
    if query:
        movements = movements.filter(
            Q(product__name__icontains=query) |
            Q(product__barcode__icontains=query) |
            Q(reason__icontains=query)
        )
    
    if movement_type:
        movements = movements.filter(movement_type=movement_type)
    
    return render(request, 'inventory/inventory_list.html', {
        'movements': movements,
        'query': query,
        'selected_type': movement_type
    })


@login_required
def inventory_adjust(request):
    """Adjust inventory for a product"""
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        movement_type = request.POST.get('movement_type')
        quantity = int(request.POST.get('quantity', 0))
        reason = request.POST.get('reason')
        
        product = get_object_or_404(Product, pk=product_id)
        previous_stock = product.stock
        
        if movement_type == 'in':
            product.stock += quantity
        elif movement_type == 'out':
            if product.stock >= quantity:
                product.stock -= quantity
            else:
                messages.error(request, 'Stock insuficiente para realizar la salida.')
                return redirect('inventory:adjust')
        elif movement_type == 'adjustment':
            product.stock = quantity
        
        product.save()
        
        # Create inventory movement record
        InventoryMovement.objects.create(
            product=product,
            movement_type=movement_type,
            quantity=quantity,
            previous_stock=previous_stock,
            new_stock=product.stock,
            reason=reason,
            user=request.user
        )
        
        messages.success(request, f'Inventario de {product.name} actualizado exitosamente.')
        return redirect('inventory:list')
    
    products = Product.objects.filter(is_active=True)
    return render(request, 'inventory/inventory_adjust.html', {
        'products': products
    })


@login_required
def low_stock_report(request):
    """Show products with low stock"""
    products = Product.objects.filter(
        is_active=True,
        stock__lte=F('min_stock')
    ).select_related('category')
    
    return render(request, 'inventory/low_stock_report.html', {
        'products': products
    })
