import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Customer, Category, Product, Cart, Order


# ---------- helpers ----------
def model_to_dict_custom(obj, fields):
    """Serialize only the requested fields, converting decimals/dates to strings."""
    data = {}
    for f in fields:
        val = getattr(obj, f)
        if hasattr(val, 'isoformat'):
            val = val.isoformat()
        data[f] = val
    return data


def json_body(request):
    try:
        return json.loads(request.body.decode('utf-8')), None
    except Exception as e:
        return None, str(e)


# ============================================================
# CUSTOMER APIs
# ============================================================
@csrf_exempt
@require_http_methods(["POST"])
def customer_add(request):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        if Customer.objects.filter(email=data.get('email', '')).exists():
            return JsonResponse({'error': 'Email already registered'}, status=400)
        customer = Customer.objects.create(
            full_name=data.get('full_name', ''),
            email=data.get('email', ''),
            phone=data.get('phone', ''),
            address=data.get('address', ''),
            password=data.get('password', ''),
        )
        return JsonResponse({'message': 'Customer created', 'customer_id': customer.customer_id}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["GET"])
def customer_list(request):
    customers = Customer.objects.all().order_by('-customer_id')
    data = [model_to_dict_custom(c, ['customer_id', 'full_name', 'email', 'phone', 'address']) for c in customers]
    return JsonResponse({'customers': data}, safe=False)


@csrf_exempt
@require_http_methods(["PUT"])
def customer_update(request, id):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        customer = Customer.objects.get(customer_id=id)
        for f in ['full_name', 'email', 'phone', 'address', 'password']:
            if f in data:
                setattr(customer, f, data[f])
        customer.save()
        return JsonResponse({'message': 'Customer updated'})
    except Customer.DoesNotExist:
        return JsonResponse({'error': 'Customer not found'}, status=404)


@csrf_exempt
@require_http_methods(["DELETE"])
def customer_delete(request, id):
    try:
        customer = Customer.objects.get(customer_id=id)
        customer.delete()
        return JsonResponse({'message': 'Customer deleted'})
    except Customer.DoesNotExist:
        return JsonResponse({'error': 'Customer not found'}, status=404)


# ============================================================
# CATEGORY APIs
# ============================================================
@csrf_exempt
@require_http_methods(["POST"])
def category_add(request):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        cat = Category.objects.create(
            category_name=data.get('category_name', ''),
            description=data.get('description', ''),
        )
        return JsonResponse({'message': 'Category created', 'category_id': cat.category_id}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["GET"])
def category_list(request):
    cats = Category.objects.all().order_by('-category_id')
    data = [model_to_dict_custom(c, ['category_id', 'category_name', 'description']) for c in cats]
    return JsonResponse({'categories': data}, safe=False)


@csrf_exempt
@require_http_methods(["PUT"])
def category_update(request, id):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        cat = Category.objects.get(category_id=id)
        for f in ['category_name', 'description']:
            if f in data:
                setattr(cat, f, data[f])
        cat.save()
        return JsonResponse({'message': 'Category updated'})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)


@csrf_exempt
@require_http_methods(["DELETE"])
def category_delete(request, id):
    try:
        cat = Category.objects.get(category_id=id)
        cat.delete()
        return JsonResponse({'message': 'Category deleted'})
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)


# ============================================================
# PRODUCT APIs
# ============================================================
@csrf_exempt
@require_http_methods(["POST"])
def product_add(request):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        product = Product.objects.create(
            product_name=data.get('product_name', ''),
            category=data.get('category', ''),
            brand=data.get('brand', ''),
            price=data.get('price', 0),
            stock=data.get('stock', 0),
            image_url=data.get('image_url', ''),
            description=data.get('description', ''),
            rating=data.get('rating', 0.0),
        )
        return JsonResponse({'message': 'Product created', 'product_id': product.product_id}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["GET"])
def product_list(request):
    products = Product.objects.all().order_by('-product_id')
    data = [model_to_dict_custom(p, ['product_id', 'product_name', 'category', 'brand',
                                     'price', 'stock', 'image_url', 'description', 'rating'])
            for p in products]
    return JsonResponse({'products': data}, safe=False)


@csrf_exempt
@require_http_methods(["PUT"])
def product_update(request, id):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        product = Product.objects.get(product_id=id)
        for f in ['product_name', 'category', 'brand', 'price', 'stock',
                 'image_url', 'description', 'rating']:
            if f in data:
                setattr(product, f, data[f])
        product.save()
        return JsonResponse({'message': 'Product updated'})
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)


@csrf_exempt
@require_http_methods(["DELETE"])
def product_delete(request, id):
    try:
        product = Product.objects.get(product_id=id)
        product.delete()
        return JsonResponse({'message': 'Product deleted'})
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)


# ============================================================
# CART APIs
# ============================================================
@csrf_exempt
@require_http_methods(["POST"])
def cart_add(request):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        qty = int(data.get('quantity', 1))
        price = float(data.get('price', 0))
        cart = Cart.objects.create(
            customer_name=data.get('customer_name', ''),
            product_name=data.get('product_name', ''),
            quantity=qty,
            price=price,
            total_price=qty * price,
        )
        return JsonResponse({'message': 'Added to cart', 'cart_id': cart.cart_id}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["GET"])
def cart_list(request):
    customer = request.GET.get('customer_name', '')
    if customer:
        items = Cart.objects.filter(customer_name=customer).order_by('-cart_id')
    else:
        items = Cart.objects.all().order_by('-cart_id')
    data = [model_to_dict_custom(c, ['cart_id', 'customer_name', 'product_name',
                                     'quantity', 'price', 'total_price'])
            for c in items]
    return JsonResponse({'cart': data}, safe=False)


@csrf_exempt
@require_http_methods(["PUT"])
def cart_update(request, id):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        cart = Cart.objects.get(cart_id=id)
        if 'quantity' in data:
            cart.quantity = int(data['quantity'])
            cart.total_price = cart.quantity * float(cart.price)
        for f in ['customer_name', 'product_name', 'price']:
            if f in data:
                setattr(cart, f, data[f])
        if 'price' in data or 'quantity' in data:
            cart.total_price = cart.quantity * float(cart.price)
        cart.save()
        return JsonResponse({'message': 'Cart updated'})
    except Cart.DoesNotExist:
        return JsonResponse({'error': 'Cart item not found'}, status=404)


@csrf_exempt
@require_http_methods(["DELETE"])
def cart_delete(request, id):
    try:
        cart = Cart.objects.get(cart_id=id)
        cart.delete()
        return JsonResponse({'message': 'Cart item deleted'})
    except Cart.DoesNotExist:
        return JsonResponse({'error': 'Cart item not found'}, status=404)


# ============================================================
# ORDER APIs
# ============================================================
@csrf_exempt
@require_http_methods(["POST"])
def order_add(request):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        order = Order.objects.create(
            customer_name=data.get('customer_name', ''),
            total_amount=data.get('total_amount', 0),
            payment_method=data.get('payment_method', ''),
            payment_status=data.get('payment_status', 'Pending'),
            delivery_status=data.get('delivery_status', 'Processing'),
        )
        return JsonResponse({'message': 'Order placed', 'order_id': order.order_id}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["GET"])
def order_list(request):
    customer = request.GET.get('customer_name', '')
    if customer:
        orders = Order.objects.filter(customer_name=customer).order_by('-order_id')
    else:
        orders = Order.objects.all().order_by('-order_id')
    data = [model_to_dict_custom(o, ['order_id', 'customer_name', 'order_date',
                                     'total_amount', 'payment_method',
                                     'payment_status', 'delivery_status'])
            for o in orders]
    return JsonResponse({'orders': data}, safe=False)


@csrf_exempt
@require_http_methods(["PUT"])
def order_update(request, id):
    data, err = json_body(request)
    if err:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    try:
        order = Order.objects.get(order_id=id)
        for f in ['customer_name', 'total_amount', 'payment_method',
                  'payment_status', 'delivery_status']:
            if f in data:
                setattr(order, f, data[f])
        order.save()
        return JsonResponse({'message': 'Order updated'})
    except Order.DoesNotExist:
        return JsonResponse({'error': 'Order not found'}, status=404)


@csrf_exempt
@require_http_methods(["DELETE"])
def order_delete(request, id):
    try:
        order = Order.objects.get(order_id=id)
        order.delete()
        return JsonResponse({'message': 'Order deleted'})
    except Order.DoesNotExist:
        return JsonResponse({'error': 'Order not found'}, status=404)


# ============================================================
# DASHBOARD STATS API
# ============================================================
@csrf_exempt
@require_http_methods(["GET"])
def dashboard_stats(request):
    total_orders = Order.objects.count()
    processing = Order.objects.filter(delivery_status='Processing').count()
    delivered = Order.objects.filter(delivery_status='Delivered').count()
    pending_payments = Order.objects.filter(payment_status='Pending').count()
    total_customers = Customer.objects.count()
    total_products = Product.objects.count()
    total_categories = Category.objects.count()
    total_revenue = sum(float(o.total_amount) for o in Order.objects.all())

    return JsonResponse({
        'total_orders': total_orders,
        'active_orders': processing,
        'delivered_orders': delivered,
        'pending_payments': pending_payments,
        'total_customers': total_customers,
        'total_products': total_products,
        'total_categories': total_categories,
        'total_revenue': total_revenue,
    })
