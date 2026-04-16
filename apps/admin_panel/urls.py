from django.urls import path
from . import views

urlpatterns = [
    path('login/',   views.admin_login,   name='admin_login'),
    path('logout/',  views.admin_logout,  name='admin_logout'),
    path('',         views.dashboard,     name='admin_dashboard'),

    # Menu
    path('menu/',                    views.menu_list,   name='admin_menu'),
    path('menu/add/',                views.menu_add,    name='admin_menu_add'),
    path('menu/<int:pk>/edit/',      views.menu_edit,   name='admin_menu_edit'),
    path('menu/<int:pk>/delete/',    views.menu_delete, name='admin_menu_delete'),
    path('menu/<int:pk>/toggle/',    views.menu_toggle, name='admin_menu_toggle'),
    path('menu/bulk/',               views.menu_bulk,   name='admin_menu_bulk'),

    # Orders
    path('orders/',                          views.orders_list,         name='admin_orders'),
    path('orders/<int:pk>/',                 views.order_detail,        name='admin_order_detail'),
    path('orders/<int:pk>/status/',          views.order_update_status, name='admin_order_status'),
    path('orders/<int:pk>/delete/',          views.order_delete,        name='admin_order_delete'),

    # Payments
    path('payments/',         views.payments_list, name='admin_payments'),

    # Reviews
    path('reviews/',                     views.reviews_list,   name='admin_reviews'),
    path('reviews/<int:pk>/approve/',    views.review_approve, name='admin_review_approve'),
    path('reviews/<int:pk>/delete/',     views.review_delete,  name='admin_review_delete'),
    path('reviews/bulk/',                views.review_bulk,    name='admin_review_bulk'),

    # Messages
    path('messages/',                views.messages_list,  name='admin_messages'),
    path('messages/<int:pk>/read/',  views.message_read,   name='admin_message_read'),
    path('messages/<int:pk>/delete/',views.message_delete, name='admin_message_delete'),

    # Customers
    path('customers/', views.customers_list, name='admin_customers'),

    # Analytics
    path('analytics/', views.analytics, name='admin_analytics'),
]
