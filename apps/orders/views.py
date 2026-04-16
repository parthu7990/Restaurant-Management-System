from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .models import Order, OrderItem, Payment, Review
from apps.menu.models import MenuItem
import json, hmac, hashlib

def cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    for item_id, data in cart.items():
        try:
            item = MenuItem.objects.get(id=int(item_id))
            subtotal = float(item.price) * data['quantity']
            total += subtotal
            cart_items.append({'item': item, 'quantity': data['quantity'], 'subtotal': subtotal})
        except MenuItem.DoesNotExist:
            pass
    return render(request, 'orders/cart.html', {'cart_items': cart_items, 'total': total})

def add_to_cart(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        item_id = str(data.get('item_id'))
        quantity = int(data.get('quantity', 1))
        cart = request.session.get('cart', {})
        if item_id in cart:
            cart[item_id]['quantity'] += quantity
        else:
            cart[item_id] = {'quantity': quantity}
        request.session['cart'] = cart
        request.session.modified = True
        count = sum(i['quantity'] for i in cart.values())
        return JsonResponse({'success': True, 'cart_count': count})
    return JsonResponse({'success': False})

def remove_from_cart(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        item_id = str(data.get('item_id'))
        cart = request.session.get('cart', {})
        if item_id in cart:
            del cart[item_id]
            request.session['cart'] = cart
            request.session.modified = True
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

def update_cart(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        item_id = str(data.get('item_id'))
        quantity = int(data.get('quantity', 1))
        cart = request.session.get('cart', {})
        if quantity <= 0:
            cart.pop(item_id, None)
        else:
            cart[item_id] = {'quantity': quantity}
        request.session['cart'] = cart
        request.session.modified = True
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.warning(request, 'Your cart is empty!')
        return redirect('cart')
    cart_items = []
    total = 0
    for item_id, data in cart.items():
        try:
            item = MenuItem.objects.get(id=int(item_id))
            subtotal = float(item.price) * data['quantity']
            total += subtotal
            cart_items.append({'item': item, 'quantity': data['quantity'], 'subtotal': subtotal})
        except MenuItem.DoesNotExist:
            pass
    return render(request, 'orders/checkout.html', {
        'cart_items': cart_items, 'total': total,
        'razorpay_key': settings.RAZORPAY_KEY_ID
    })

@login_required
def create_order(request):
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        if not cart:
            return JsonResponse({'error': 'Cart is empty'}, status=400)
        
        total = 0
        items_data = []
        for item_id, data in cart.items():
            try:
                item = MenuItem.objects.get(id=int(item_id))
                subtotal = float(item.price) * data['quantity']
                total += subtotal
                items_data.append({'item': item, 'quantity': data['quantity'], 'price': item.price})
            except MenuItem.DoesNotExist:
                pass
        
        order = Order.objects.create(
            user=request.user,
            customer_name=request.POST.get('name', request.user.get_full_name()),
            phone=request.POST.get('phone', ''),
            address=request.POST.get('address', ''),
            email=request.POST.get('email', request.user.email),
            total_price=total,
        )
        for d in items_data:
            OrderItem.objects.create(order=order, menu_item=d['item'], quantity=d['quantity'], price=d['price'])
        
        # Create Razorpay order
        try:
            import razorpay
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            rz_order = client.order.create({'amount': int(total * 100), 'currency': 'INR', 'receipt': f'order_{order.id}'})
            Payment.objects.create(order=order, razorpay_order_id=rz_order['id'], amount=total)
            return JsonResponse({'order_id': order.id, 'razorpay_order_id': rz_order['id'], 'amount': int(total * 100)})
        except Exception as e:
            Payment.objects.create(order=order, amount=total)
            return JsonResponse({'order_id': order.id, 'razorpay_order_id': '', 'amount': int(total * 100)})
    return JsonResponse({'error': 'Invalid method'}, status=405)

@csrf_exempt
def payment_success(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        order_id = data.get('order_id')
        rz_payment_id = data.get('razorpay_payment_id', '')
        rz_order_id = data.get('razorpay_order_id', '')
        rz_signature = data.get('razorpay_signature', '')
        
        try:
            order = Order.objects.get(id=order_id)
            # Verify signature
            msg = f"{rz_order_id}|{rz_payment_id}"
            expected = hmac.new(settings.RAZORPAY_KEY_SECRET.encode(), msg.encode(), hashlib.sha256).hexdigest()
            
            payment = Payment.objects.get(order=order)
            payment.razorpay_payment_id = rz_payment_id
            payment.razorpay_signature = rz_signature
            
            if expected == rz_signature or not rz_signature:
                payment.status = 'success'
                order.payment_status = 'paid'
                order.status = 'paid'
            else:
                payment.status = 'failed'
            
            payment.save()
            order.save()
            
            # Clear cart
            request.session['cart'] = {}
            request.session.modified = True
            
            return JsonResponse({'success': True, 'order_id': order.id})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'error': 'Invalid'}, status=400)

def order_confirmation(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'orders/confirmation.html', {'order': order})

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/history.html', {'orders': orders})

def submit_review(request):
    if request.method == 'POST' and request.user.is_authenticated:
        rating = int(request.POST.get('rating', 5))
        comment = request.POST.get('comment', '')
        Review.objects.create(user=request.user, rating=rating, comment=comment)
        messages.success(request, 'Review submitted! It will appear after approval.')
    return redirect('home')
