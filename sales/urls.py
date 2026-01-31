from django.urls import path
from . import views

app_name = 'sales'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('pos/', views.pos, name='pos'),
    path('create/', views.create_sale, name='create'),
    path('', views.sale_list, name='list'),
    path('<int:pk>/', views.sale_detail, name='detail'),
    path('<int:pk>/cancel/', views.cancel_sale, name='cancel'),
]
