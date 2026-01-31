from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, Count, F
from django.http import JsonResponse
from django.utils import timezone
from decimal import Decimal
import json
from datetime import datetime, timedelta
from .models import Sale, SaleItem
from products.models import Product
from customers.models import Customer
from inventory.models import InventoryMovement


@login_required
def dashboard(request):
    """Main dashboard view"""
    today = timezone.now().date()
    
    # Today's sales
    today_sales = Sale.objects.filter(
        created_at__date=today,
        status='completed'
    ).aggregate(
        total=Sum('total'),
        count=Count('id')
    )
    
    # This month's sales
    month_start = today.replace(day=1)
    month_sales = Sale.objects.filter(
        created_at__date__gte=month_start,
        status='completed'
    ).aggregate(
        total=Sum('total'),
        count=Count('id')
    )
    
    # Low stock products
    low_stock_products = Product.objects.filter(
        is_active=True,
        stock__lte=F('min_stock')
    )[:5]
    
    # Recent sales
    recent_sales = Sale.objects.filter(
        status='completed'
    ).select_related('customer', 'user')[:10]
    
    context = {
        'today_sales_total': today_sales['total'] or 0,
        'today_sales_count': today_sales['count'] or 0,
        'month_sales_total': month_sales['total'] or 0,
        'month_sales_count': month_sales['count'] or 0,
        'low_stock_products': low_stock_products,
        'recent_sales': recent_sales,
    }
    
    return render(request, 'sales/dashboard.html', context)


@login_required
def pos(request):
    """Point of Sale interface"""
    products = Product.objects.filter(is_active=True).select_related('category')
    customers = Customer.objects.filter(is_active=True)
    
    return render(request, 'sales/pos.html', {
        'products': products,
        'customers': customers
    })


@login_required
def create_sale(request):
    """Create a new sale (AJAX endpoint)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Generate sale number
            last_sale = Sale.objects.order_by('-id').first()
            if last_sale:
                last_number = int(last_sale.sale_number.split('-')[1])
                sale_number = f"SALE-{last_number + 1:06d}"
            else:
                sale_number = "SALE-000001"
            
            # Create sale
            sale = Sale.objects.create(
                sale_number=sale_number,
                customer_id=data.get('customer_id') or None,
                user=request.user,
                payment_method=data.get('payment_method', 'cash'),
                discount=Decimal(str(data.get('discount', 0))),
                notes=data.get('notes', '')
            )
            
            # Create sale items and update inventory
            for item_data in data.get('items', []):
                product = Product.objects.get(id=item_data['product_id'])
                
                # Check stock
                if product.stock < item_data['quantity']:
                    sale.delete()
                    return JsonResponse({
                        'success': False,
                        'message': f'Stock insuficiente para {product.name}'
                    })
                
                # Create sale item
                SaleItem.objects.create(
                    sale=sale,
                    product=product,
                    quantity=item_data['quantity'],
                    unit_price=product.price
                )
                
                # Update product stock
                previous_stock = product.stock
                product.stock -= item_data['quantity']
                product.save()
                
                # Create inventory movement
                InventoryMovement.objects.create(
                    product=product,
                    movement_type='out',
                    quantity=item_data['quantity'],
                    previous_stock=previous_stock,
                    new_stock=product.stock,
                    reason=f'Venta #{sale.sale_number}',
                    user=request.user
                )
            
            # Calculate totals
            sale.calculate_totals()
            
            return JsonResponse({
                'success': True,
                'sale_id': sale.id,
                'sale_number': sale.sale_number,
                'total': str(sale.total)
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': str(e)
            })
    
    return JsonResponse({'success': False, 'message': 'Método no permitido'})


@login_required
def sale_list(request):
    """List all sales"""
    query = request.GET.get('q', '')
    status = request.GET.get('status', '')
    
    sales = Sale.objects.select_related('customer', 'user')
    
    if query:
        sales = sales.filter(
            Q(sale_number__icontains=query) |
            Q(customer__first_name__icontains=query) |
            Q(customer__last_name__icontains=query)
        )
    
    if status:
        sales = sales.filter(status=status)
    
    return render(request, 'sales/sale_list.html', {
        'sales': sales,
        'query': query,
        'selected_status': status
    })


@login_required
def sale_detail(request, pk):
    """View sale details"""
    sale = get_object_or_404(
        Sale.objects.select_related('customer', 'user').prefetch_related('items__product'),
        pk=pk
    )
    
    return render(request, 'sales/sale_detail.html', {
        'sale': sale
    })


@login_required
def cancel_sale(request, pk):
    """Cancel a sale"""
    sale = get_object_or_404(Sale, pk=pk)
    
    if sale.status == 'completed':
        # Restore inventory
        for item in sale.items.all():
            product = item.product
            previous_stock = product.stock
            product.stock += item.quantity
            product.save()
            
            # Create inventory movement
            InventoryMovement.objects.create(
                product=product,
                movement_type='in',
                quantity=item.quantity,
                previous_stock=previous_stock,
                new_stock=product.stock,
                reason=f'Cancelación de venta #{sale.sale_number}',
                user=request.user
            )
        
        sale.status = 'cancelled'
        sale.save()
        
        messages.success(request, f'Venta #{sale.sale_number} cancelada exitosamente.')
    else:
        messages.error(request, 'No se puede cancelar esta venta.')
    
    return redirect('sales:detail', pk=pk)
