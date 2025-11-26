from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('products/', views.products_list, name='products'),
    path('products/<slug:slug>/', views.product_detail, name='product_detail'),
]