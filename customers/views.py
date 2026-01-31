from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Customer


@login_required
def customer_list(request):
    """List all customers"""
    query = request.GET.get('q', '')
    customers = Customer.objects.filter(is_active=True)
    
    if query:
        customers = customers.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query) |
            Q(phone__icontains=query)
        )
    
    return render(request, 'customers/customer_list.html', {
        'customers': customers,
        'query': query
    })


@login_required
def customer_create(request):
    """Create a new customer"""
    if request.method == 'POST':
        customer = Customer.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            postal_code=request.POST.get('postal_code'),
            notes=request.POST.get('notes')
        )
        messages.success(request, f'Cliente {customer.get_full_name()} creado exitosamente.')
        return redirect('customers:list')
    
    return render(request, 'customers/customer_form.html')


@login_required
def customer_edit(request, pk):
    """Edit an existing customer"""
    customer = get_object_or_404(Customer, pk=pk)
    
    if request.method == 'POST':
        customer.first_name = request.POST.get('first_name')
        customer.last_name = request.POST.get('last_name')
        customer.email = request.POST.get('email')
        customer.phone = request.POST.get('phone')
        customer.address = request.POST.get('address')
        customer.city = request.POST.get('city')
        customer.state = request.POST.get('state')
        customer.postal_code = request.POST.get('postal_code')
        customer.notes = request.POST.get('notes')
        customer.save()
        
        messages.success(request, f'Cliente {customer.get_full_name()} actualizado exitosamente.')
        return redirect('customers:list')
    
    return render(request, 'customers/customer_form.html', {
        'customer': customer
    })


@login_required
def customer_delete(request, pk):
    """Delete a customer (soft delete)"""
    customer = get_object_or_404(Customer, pk=pk)
    customer.is_active = False
    customer.save()
    messages.success(request, f'Cliente {customer.get_full_name()} eliminado exitosamente.')
    return redirect('customers:list')
