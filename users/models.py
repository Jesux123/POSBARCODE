from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom User model with role-based access"""
    
    ROLE_CHOICES = [
        ('developer', 'Desarrollador'),
        ('admin', 'Administrador'),
        ('manager', 'Gerente'),
        ('cashier', 'Cajero'),
    ]
    
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='cashier',
        verbose_name='Rol'
    )
    phone = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        verbose_name='Teléfono'
    )
    address = models.TextField(
        blank=True,
        null=True,
        verbose_name='Dirección'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de creación')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Fecha de actualización')
    
    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    def is_developer(self):
        return self.role == 'developer'
    
    def is_admin(self):
        return self.role in ['developer', 'admin']
    
    def is_manager(self):
        return self.role in ['developer', 'admin', 'manager']
    
    def is_cashier(self):
        return self.role in ['developer', 'admin', 'manager', 'cashier']
