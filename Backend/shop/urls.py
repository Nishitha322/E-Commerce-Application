from django.urls import path
from . import views

urlpatterns = [
    # Customers
    path('customers/add/', views.customer_add),
    path('customers/', views.customer_list),
    path('customers/update/<int:id>/', views.customer_update),
    path('customers/delete/<int:id>/', views.customer_delete),

    # Categories
    path('categories/add/', views.category_add),
    path('categories/', views.category_list),
    path('categories/update/<int:id>/', views.category_update),
    path('categories/delete/<int:id>/', views.category_delete),

    # Products
    path('products/add/', views.product_add),
    path('products/', views.product_list),
    path('products/update/<int:id>/', views.product_update),
    path('products/delete/<int:id>/', views.product_delete),

    # Cart
    path('cart/add/', views.cart_add),
    path('cart/', views.cart_list),
    path('cart/update/<int:id>/', views.cart_update),
    path('cart/delete/<int:id>/', views.cart_delete),

    # Orders
    path('orders/add/', views.order_add),
    path('orders/', views.order_list),
    path('orders/update/<int:id>/', views.order_update),
    path('orders/delete/<int:id>/', views.order_delete),

    # Dashboard
    path('dashboard/stats/', views.dashboard_stats),
]
