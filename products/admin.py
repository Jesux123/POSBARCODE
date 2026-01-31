from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    ordering = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'barcode', 'sku', 'category', 'price', 'stock', 'is_low_stock', 'is_active', 'created_at']
    list_filter = ['is_active', 'category', 'created_at']
    search_fields = ['name', 'barcode', 'sku', 'description']
    ordering = ['-created_at']
    list_per_page = 25
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('name', 'description', 'category', 'image')
        }),
        ('Códigos', {
            'fields': ('barcode', 'sku')
        }),
        ('Precios e Inventario', {
            'fields': ('price', 'cost', 'stock', 'min_stock')
        }),
        ('Estado', {
            'fields': ('is_active',)
        }),
    )
    
    def is_low_stock(self, obj):
        return obj.is_low_stock()
    is_low_stock.boolean = True
    is_low_stock.short_description = 'Stock bajo'
