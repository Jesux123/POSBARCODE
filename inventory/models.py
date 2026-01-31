from django.db import models
from django.conf import settings
from products.models import Product


class InventoryMovement(models.Model):
    """Inventory movement tracking"""
    
    MOVEMENT_TYPES = [
        ('in', 'Entrada'),
        ('out', 'Salida'),
        ('adjustment', 'Ajuste'),
    ]
    
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='inventory_movements',
        verbose_name='Producto'
    )
    movement_type = models.CharField(
        max_length=20,
        choices=MOVEMENT_TYPES,
        verbose_name='Tipo de movimiento'
    )
    quantity = models.IntegerField(verbose_name='Cantidad')
    previous_stock = models.IntegerField(verbose_name='Stock anterior')
    new_stock = models.IntegerField(verbose_name='Stock nuevo')
    reason = models.TextField(verbose_name='Razón')
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Usuario'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de creación')
    
    class Meta:
        verbose_name = 'Movimiento de inventario'
        verbose_name_plural = 'Movimientos de inventario'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.product.name} - {self.get_movement_type_display()} ({self.quantity})"
