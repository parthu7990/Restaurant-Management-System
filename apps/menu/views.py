from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import MenuItem, CATEGORY_CHOICES

def home(request):
    featured = MenuItem.objects.filter(is_featured=True, is_available=True)[:6]
    from apps.orders.models import Review
    reviews = Review.objects.filter(approved=True).order_by('-created_at')[:6]
    return render(request, 'home/index.html', {'featured': featured, 'reviews': reviews})

def menu(request):
    category = request.GET.get('category', '')
    search = request.GET.get('search', '')
    items = MenuItem.objects.filter(is_available=True)
    if category:
        items = items.filter(category=category)
    if search:
        items = items.filter(name__icontains=search)
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = [{
            'id': item.id,
            'name': item.name,
            'price': str(item.price),
            'description': item.description,
            'image': item.get_image(),
            'is_veg': item.is_veg,
            'category': item.get_category_display(),
        } for item in items]
        return JsonResponse({'items': data})
    
    return render(request, 'menu/menu.html', {
        'items': items,
        'categories': CATEGORY_CHOICES,
        'active_category': category,
    })

def item_detail(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'id': item.id,
            'name': item.name,
            'price': str(item.price),
            'description': item.description,
            'image': item.get_image(),
            'is_veg': item.is_veg,
            'category': item.get_category_display(),
        })
    return render(request, 'menu/detail.html', {'item': item})

def contact(request):
    from apps.orders.models import ContactMessage
    from django.contrib import messages
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        ContactMessage.objects.create(name=name, email=email, message=message)
        messages.success(request, 'Message sent successfully! We will contact you soon.')
    return render(request, 'home/contact.html')
