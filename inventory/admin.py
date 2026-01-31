from django.contrib import admin
from .models import InventoryMovement


@admin.register(InventoryMovement)
class InventoryMovementAdmin(admin.ModelAdmin):
    list_display = ['product', 'movement_type', 'quantity', 'previous_stock', 'new_stock', 'user', 'created_at']
    list_filter = ['movement_type', 'created_at', 'product__category']
    search_fields = ['product__name', 'product__barcode', 'reason']
    ordering = ['-created_at']
    list_per_page = 25
    readonly_fields = ['previous_stock', 'new_stock', 'user', 'created_at']
    
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
