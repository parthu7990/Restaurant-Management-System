from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate
from django.contrib import messages
from django.db.models import Sum, Count, Q
from django.http import JsonResponse
from django.utils import timezone
from datetime import timedelta
from django.views.decorators.http import require_POST
import json

# ─── Auth decorator ───────────────────────────────────────────────────────────
def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.session.get('admin_logged_in'):
            return redirect('admin_login')
        return view_func(request, *args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper

# ─── Login / Logout ───────────────────────────────────────────────────────────
def admin_login(request):
    if request.session.get('admin_logged_in'):
        return redirect('admin_dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        from apps.users.models import CustomUser
        user = authenticate(request, username=username, password=password)
        if user and (user.is_superuser or user.is_admin_user):
            request.session['admin_logged_in'] = True
            request.session['admin_username'] = user.username
            request.session['admin_name'] = user.get_full_name() or user.username
            messages.success(request, f'Welcome back, {user.get_full_name() or user.username}!')
            return redirect('admin_dashboard')
        messages.error(request, 'Invalid credentials or insufficient permissions!')
    return render(request, 'admin_panel/login.html')

def admin_logout(request):
    request.session.pop('admin_logged_in', None)
    request.session.pop('admin_username', None)
    return redirect('admin_login')

# ─── Dashboard ────────────────────────────────────────────────────────────────
@admin_required
def dashboard(request):
    from apps.orders.models import Order, Payment, Review, ContactMessage
    from apps.menu.models import MenuItem
    from apps.users.models import CustomUser

    today = timezone.now().date()
    total_orders    = Order.objects.count()
    total_revenue   = Payment.objects.filter(status='success').aggregate(s=Sum('amount'))['s'] or 0
    pending_orders  = Order.objects.filter(status='pending').count()
    total_items     = MenuItem.objects.count()
    total_customers = CustomUser.objects.filter(is_admin_user=False, is_superuser=False).count()
    today_orders    = Order.objects.filter(created_at__date=today).count()
    pending_reviews = Review.objects.filter(approved=False).count()
    unread_msgs     = ContactMessage.objects.filter(is_read=False).count()

    # 7-day chart
    chart = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        cnt = Order.objects.filter(created_at__date=day).count()
        rev = Payment.objects.filter(status='success', created_at__date=day).aggregate(s=Sum('amount'))['s'] or 0
        chart.append({'day': day.strftime('%a %d'), 'count': cnt, 'revenue': float(rev)})

    # Category breakdown
    from apps.menu.models import CATEGORY_CHOICES
    cat_stats = []
    for key, name in CATEGORY_CHOICES:
        c = MenuItem.objects.filter(category=key).count()
        cat_stats.append({'name': name, 'count': c})

    # Status breakdown
    status_counts = {s: Order.objects.filter(status=s).count()
                     for s in ['pending','paid','preparing','completed','cancelled']}

    recent_orders  = Order.objects.select_related('user').prefetch_related('items__menu_item').order_by('-created_at')[:8]
    recent_reviews = Review.objects.filter(approved=False).order_by('-created_at')[:5]

    return render(request, 'admin_panel/dashboard.html', {
        'total_orders': total_orders, 'total_revenue': total_revenue,
        'pending_orders': pending_orders, 'total_items': total_items,
        'total_customers': total_customers, 'today_orders': today_orders,
        'pending_reviews': pending_reviews, 'unread_msgs': unread_msgs,
        'chart_data': json.dumps(chart),
        'cat_stats': json.dumps(cat_stats),
        'status_counts': json.dumps(status_counts),
        'recent_orders': recent_orders,
        'recent_reviews': recent_reviews,
    })

# ─── Menu Management ──────────────────────────────────────────────────────────
@admin_required
def menu_list(request):
    from apps.menu.models import MenuItem, CATEGORY_CHOICES
    category = request.GET.get('cat', '')
    search   = request.GET.get('q', '')
    items    = MenuItem.objects.all().order_by('category', 'name')
    if category:
        items = items.filter(category=category)
    if search:
        items = items.filter(Q(name__icontains=search) | Q(description__icontains=search))
    # Stats per category
    cat_counts = {k: MenuItem.objects.filter(category=k).count() for k, _ in CATEGORY_CHOICES}
    return render(request, 'admin_panel/menu_list.html', {
        'items': items, 'categories': CATEGORY_CHOICES,
        'cat_counts': cat_counts, 'active_cat': category, 'search': search,
    })

@admin_required
def menu_add(request):
    from apps.menu.models import MenuItem, CATEGORY_CHOICES
    if request.method == 'POST':
        item = MenuItem(
            name        = request.POST.get('name', '').strip(),
            category    = request.POST.get('category'),
            price       = request.POST.get('price'),
            description = request.POST.get('description', '').strip(),
            image_url   = request.POST.get('image_url', '').strip(),
            is_veg      = 'is_veg'      in request.POST,
            is_featured = 'is_featured' in request.POST,
            is_available= 'is_available' in request.POST,
        )
        if request.FILES.get('image'):
            item.image = request.FILES['image']
        item.save()
        messages.success(request, f'✅ "{item.name}" added to menu successfully!')
        if request.POST.get('add_another'):
            return redirect('admin_menu_add')
        return redirect('admin_menu')
    return render(request, 'admin_panel/menu_form.html', {
        'categories': CATEGORY_CHOICES, 'action': 'Add', 'item': None,
    })

@admin_required
def menu_edit(request, pk):
    from apps.menu.models import MenuItem, CATEGORY_CHOICES
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        item.name        = request.POST.get('name', '').strip()
        item.category    = request.POST.get('category')
        item.price       = request.POST.get('price')
        item.description = request.POST.get('description', '').strip()
        item.is_veg      = 'is_veg'      in request.POST
        item.is_featured = 'is_featured' in request.POST
        item.is_available= 'is_available' in request.POST
        # Image handling
        if request.FILES.get('image'):
            item.image = request.FILES['image']
            item.image_url = ''  # clear URL when file uploaded
        elif request.POST.get('image_url', '').strip():
            item.image_url = request.POST.get('image_url', '').strip()
            if 'remove_image' in request.POST:
                item.image = None
        elif 'remove_image' in request.POST:
            item.image = None
            item.image_url = ''
        item.save()
        messages.success(request, f'✅ "{item.name}" updated successfully!')
        return redirect('admin_menu')
    return render(request, 'admin_panel/menu_form.html', {
        'item': item, 'categories': CATEGORY_CHOICES, 'action': 'Edit',
    })

@admin_required
def menu_delete(request, pk):
    from apps.menu.models import MenuItem
    item = get_object_or_404(MenuItem, pk=pk)
    name = item.name
    item.delete()
    messages.success(request, f'🗑️ "{name}" deleted.')
    return redirect('admin_menu')

@admin_required
def menu_toggle(request, pk):
    """Quick toggle available/featured via AJAX"""
    from apps.menu.models import MenuItem
    item  = get_object_or_404(MenuItem, pk=pk)
    field = request.GET.get('field', 'is_available')
    if field in ('is_available', 'is_featured', 'is_veg'):
        setattr(item, field, not getattr(item, field))
        item.save()
        return JsonResponse({'success': True, 'value': getattr(item, field)})
    return JsonResponse({'success': False})

@admin_required
def menu_bulk(request):
    """Bulk actions: delete / toggle availability"""
    if request.method == 'POST':
        from apps.menu.models import MenuItem
        ids    = request.POST.getlist('selected_ids')
        action = request.POST.get('bulk_action')
        if ids and action:
            qs = MenuItem.objects.filter(pk__in=ids)
            if action == 'delete':
                count = qs.count(); qs.delete()
                messages.success(request, f'🗑️ {count} items deleted.')
            elif action == 'enable':
                qs.update(is_available=True)
                messages.success(request, f'✅ {len(ids)} items enabled.')
            elif action == 'disable':
                qs.update(is_available=False)
                messages.success(request, f'⛔ {len(ids)} items disabled.')
            elif action == 'feature':
                qs.update(is_featured=True)
                messages.success(request, f'⭐ {len(ids)} items featured.')
            elif action == 'unfeature':
                qs.update(is_featured=False)
                messages.success(request, f'Unfeatured {len(ids)} items.')
    return redirect('admin_menu')

# ─── Order Management ─────────────────────────────────────────────────────────
@admin_required
def orders_list(request):
    from apps.orders.models import Order, ORDER_STATUS
    status_filter  = request.GET.get('status', '')
    search         = request.GET.get('q', '')
    payment_filter = request.GET.get('pay', '')

    orders = Order.objects.prefetch_related('items__menu_item').order_by('-created_at')
    if status_filter:
        orders = orders.filter(status=status_filter)
    if payment_filter:
        orders = orders.filter(payment_status=payment_filter)
    if search:
        orders = orders.filter(
            Q(customer_name__icontains=search) |
            Q(phone__icontains=search) |
            Q(id__icontains=search)
        )

    # Counts for filter tabs
    counts = {s: Order.objects.filter(status=s).count() for s, _ in ORDER_STATUS}
    counts['all'] = Order.objects.count()

    return render(request, 'admin_panel/orders_list.html', {
        'orders': orders, 'statuses': ORDER_STATUS,
        'counts': counts, 'active_status': status_filter,
        'search': search, 'payment_filter': payment_filter,
    })

@admin_required
def order_detail(request, pk):
    from apps.orders.models import Order, ORDER_STATUS
    order = get_object_or_404(Order, pk=pk)
    payment = getattr(order, 'payment', None)
    return render(request, 'admin_panel/order_detail.html', {
        'order': order, 'payment': payment, 'statuses': ORDER_STATUS,
    })

@admin_required
def order_update_status(request, pk):
    from apps.orders.models import Order
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        old = order.get_status_display()
        order.status = request.POST.get('status', order.status)
        # Also allow updating payment status
        if request.POST.get('payment_status'):
            order.payment_status = request.POST.get('payment_status')
        order.save()
        new = order.get_status_display()
        messages.success(request, f'✅ Order #GWL{order.id:04d}: {old} → {new}')
        if request.POST.get('redirect_detail'):
            return redirect('admin_order_detail', pk=pk)
    return redirect('admin_orders')

@admin_required
def order_delete(request, pk):
    from apps.orders.models import Order
    order = get_object_or_404(Order, pk=pk)
    order.delete()
    messages.success(request, f'Order deleted.')
    return redirect('admin_orders')

# ─── Payments ────────────────────────────────────────────────────────────────
@admin_required
def payments_list(request):
    from apps.orders.models import Payment
    status_filter = request.GET.get('status', '')
    payments = Payment.objects.select_related('order').order_by('-created_at')
    if status_filter:
        payments = payments.filter(status=status_filter)
    total_success = Payment.objects.filter(status='success').aggregate(s=Sum('amount'))['s'] or 0
    total_failed  = Payment.objects.filter(status='failed').count()
    total_pending = Payment.objects.filter(status='pending').count()
    return render(request, 'admin_panel/payments_list.html', {
        'payments': payments, 'total_success': total_success,
        'total_failed': total_failed, 'total_pending': total_pending,
        'active_status': status_filter,
    })

# ─── Reviews ─────────────────────────────────────────────────────────────────
@admin_required
def reviews_list(request):
    from apps.orders.models import Review
    status_filter = request.GET.get('status', '')
    reviews = Review.objects.select_related('user').order_by('-created_at')
    if status_filter == 'approved':
        reviews = reviews.filter(approved=True)
    elif status_filter == 'pending':
        reviews = reviews.filter(approved=False)
    total_approved = Review.objects.filter(approved=True).count()
    total_pending  = Review.objects.filter(approved=False).count()
    return render(request, 'admin_panel/reviews_list.html', {
        'reviews': reviews, 'total_approved': total_approved,
        'total_pending': total_pending, 'active_status': status_filter,
    })

@admin_required
def review_approve(request, pk):
    from apps.orders.models import Review
    review = get_object_or_404(Review, pk=pk)
    review.approved = not review.approved
    review.save()
    action = 'approved' if review.approved else 'unapproved'
    messages.success(request, f'Review {action} successfully.')
    return redirect('admin_reviews')

@admin_required
def review_bulk(request):
    if request.method == 'POST':
        from apps.orders.models import Review
        ids    = request.POST.getlist('selected_ids')
        action = request.POST.get('bulk_action')
        if ids and action:
            qs = Review.objects.filter(pk__in=ids)
            if action == 'approve':
                qs.update(approved=True)
                messages.success(request, f'✅ {len(ids)} reviews approved.')
            elif action == 'unapprove':
                qs.update(approved=False)
                messages.success(request, f'⏳ {len(ids)} reviews unapproved.')
            elif action == 'delete':
                count = qs.count(); qs.delete()
                messages.success(request, f'🗑️ {count} reviews deleted.')
    return redirect('admin_reviews')

@admin_required
def review_delete(request, pk):
    from apps.orders.models import Review
    review = get_object_or_404(Review, pk=pk)
    review.delete()
    messages.success(request, 'Review deleted.')
    return redirect('admin_reviews')

# ─── Contact Messages ─────────────────────────────────────────────────────────
@admin_required
def messages_list(request):
    from apps.orders.models import ContactMessage
    status_filter = request.GET.get('status', '')
    msgs = ContactMessage.objects.all().order_by('-created_at')
    if status_filter == 'unread':
        msgs = msgs.filter(is_read=False)
    elif status_filter == 'read':
        msgs = msgs.filter(is_read=True)
    total_unread = ContactMessage.objects.filter(is_read=False).count()
    return render(request, 'admin_panel/messages_list.html', {
        'messages': msgs, 'total_unread': total_unread,
        'active_status': status_filter,
    })

@admin_required
def message_read(request, pk):
    from apps.orders.models import ContactMessage
    msg = get_object_or_404(ContactMessage, pk=pk)
    msg.is_read = not msg.is_read
    msg.save()
    return redirect('admin_messages')

@admin_required
def message_delete(request, pk):
    from apps.orders.models import ContactMessage
    msg = get_object_or_404(ContactMessage, pk=pk)
    msg.delete()
    messages.success(request, 'Message deleted.')
    return redirect('admin_messages')

# ─── Customers ────────────────────────────────────────────────────────────────
@admin_required
def customers_list(request):
    from apps.users.models import CustomUser
    from apps.orders.models import Order
    search = request.GET.get('q', '')
    customers = CustomUser.objects.filter(is_superuser=False, is_admin_user=False).order_by('-date_joined')
    if search:
        customers = customers.filter(Q(username__icontains=search) | Q(email__icontains=search) | Q(first_name__icontains=search))
    return render(request, 'admin_panel/customers_list.html', {'customers': customers, 'search': search})

# ─── Analytics ────────────────────────────────────────────────────────────────
@admin_required
def analytics(request):
    from apps.orders.models import Order, OrderItem, Payment
    from apps.menu.models import MenuItem

    # Top selling items
    top_items = OrderItem.objects.values('menu_item__name', 'menu_item__category').annotate(
        total_qty=Sum('quantity'), total_rev=Sum('price')
    ).order_by('-total_qty')[:10]

    # Monthly revenue (last 6 months)
    monthly = []
    for i in range(5, -1, -1):
        d = timezone.now() - timedelta(days=30*i)
        rev = Payment.objects.filter(
            status='success',
            created_at__year=d.year,
            created_at__month=d.month
        ).aggregate(s=Sum('amount'))['s'] or 0
        cnt = Order.objects.filter(created_at__year=d.year, created_at__month=d.month).count()
        monthly.append({'month': d.strftime('%b %Y'), 'revenue': float(rev), 'orders': cnt})

    # 30-day daily
    daily = []
    for i in range(29, -1, -1):
        day = timezone.now().date() - timedelta(days=i)
        cnt = Order.objects.filter(created_at__date=day).count()
        daily.append({'day': day.strftime('%d %b'), 'count': cnt})

    return render(request, 'admin_panel/analytics.html', {
        'top_items': top_items,
        'monthly_data': json.dumps(monthly),
        'daily_data': json.dumps(daily),
    })
