from django.contrib import admin
from .models import Sale, SaleItem


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 0
    readonly_fields = ['subtotal']


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['sale_number', 'customer', 'user', 'total', 'payment_method', 'status', 'created_at']
    list_filter = ['status', 'payment_method', 'created_at']
    search_fields = ['sale_number', 'customer__first_name', 'customer__last_name']
    ordering = ['-created_at']
    list_per_page = 25
    inlines = [SaleItemInline]
    readonly_fields = ['sale_number', 'subtotal', 'tax', 'total', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Información de Venta', {
            'fields': ('sale_number', 'customer', 'user', 'status')
        }),
        ('Totales', {
            'fields': ('subtotal', 'tax', 'discount', 'total')
        }),
        ('Pago', {
            'fields': ('payment_method', 'notes')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(SaleItem)
class SaleItemAdmin(admin.ModelAdmin):
    list_display = ['sale', 'product', 'quantity', 'unit_price', 'subtotal']
    list_filter = ['sale__created_at']
    search_fields = ['sale__sale_number', 'product__name']
    readonly_fields = ['subtotal']
