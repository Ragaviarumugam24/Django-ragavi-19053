from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    
    # This is the line Django was looking for!
    path('cart/', views.cart, name='cart'), 
    
    path('success/', views.success, name='success'),
]