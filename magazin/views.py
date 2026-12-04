from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Order, OrderItem

# --- ГЛАВНАЯ СТРАНИЦА ---
def product_list(request):
    products = Product.objects.filter(is_available=True)
    return render(request, 'magazin/product_list.html', {'products': products})

# --- КОРЗИНА ---
def cart_add(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)
    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1
    request.session['cart'] = cart
    return redirect('cart_detail')

def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        item_total = product.price * quantity
        total_price += item_total
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'item_total': item_total
        })
    return render(request, 'magazin/cart_detail.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })

def cart_remove(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)
    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart
    return redirect('cart_detail')

# --- ОФОРМЛЕНИЕ ЗАКАЗА ---
def order_create(request):
    cart = request.session.get('cart', {})
    
    if not cart:
        return redirect('product_list') # Если корзина пуста, нечего оформлять

    if request.method == 'POST':
        # Создаем сам заказ
        order = Order.objects.create(
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            address=request.POST['address']
        )
        # Переносим товары из корзины в базу данных
        for product_id, quantity in cart.items():
            product = get_object_or_404(Product, id=product_id)
            OrderItem.objects.create(
                order=order,
                product=product,
                price=product.price,
                quantity=quantity
            )
        # Очищаем корзину после успешного оформления
        request.session['cart'] = {}
        return render(request, 'magazin/order_created.html', {'order': order})
    else:
        # Если это просто заход на страницу (GET), показываем форму
        return render(request, 'magazin/order_create.html')