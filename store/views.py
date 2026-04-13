from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
import random

def home(request):
    products = Product.objects.all()
    # Calculate how many items are in the cart for the navbar badge
    cart = request.session.get('cart', {})
    cart_length = sum(cart.values()) 
    
    return render(request, 'store/home.html', {
        'products': products, 
        'cart_length': cart_length
    })

def add_to_cart(request, product_id):
    # Get the product, or return a 404 error if it doesn't exist
    product = get_object_or_404(Product, id=product_id)
    
    # Get the cart from the session, or create an empty dictionary if it doesn't exist
    cart = request.session.get('cart', {})
    
    # Dictionary keys must be strings in Django sessions
    str_id = str(product_id)
    
    # Add item or increase quantity
    if str_id in cart:
        cart[str_id] += 1
    else:
        cart[str_id] = 1
        
    # Save the cart back to the session
    request.session['cart'] = cart
    return redirect('home')

def cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })
        
    return render(request, 'store/cart.html', {
        'cart_items': cart_items, 
        'total': total, 
        'cart_length': sum(cart.values())
    })

def success(request):
    cart = request.session.get('cart', {})
    total = 0
    
    # Calculate final total before clearing
    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        total += product.price * quantity

    # Clear the cart now that the order is placed
    request.session['cart'] = {}
    
    # Generate a random 4-digit order number
    order_number = random.randint(1000, 9999)
    
    return render(request, 'store/success.html', {
        'name': 'Guest',
        'order_number': order_number,
        'total': total,
        'cart_length': sum(cart.values())
    })