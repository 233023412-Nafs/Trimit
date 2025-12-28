from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from .models import Product


# ---------- cart helpers ----------
def _get_cart(request):
    # {"product_id": quantity}
    return request.session.get("cart", {})

def _save_cart(request, cart: dict):
    request.session["cart"] = cart
    request.session.modified = True

def _cart_count(cart: dict) -> int:
    return sum(int(v) for v in cart.values()) if cart else 0

def _cart_receipt_data(request):
    cart = _get_cart(request)
    ids = [int(pid) for pid in cart.keys()]
    products = Product.objects.filter(id__in=ids)

    items = []
    total_items = 0
    subtotal = 0

    for p in products:
        qty = int(cart.get(str(p.id), 0))
        if qty <= 0:
            continue

        line_total = float(p.price) * qty
        items.append({
            "id": p.id,
            "name": p.name,
            "price": float(p.price),
            "quantity": qty,
            "total": line_total,
            "image": p.image.url if p.image else "",
        })

        total_items += qty
        subtotal += line_total

    return items, total_items, subtotal


# ---------- Pages ----------
def home(request):
    products = Product.objects.all()
    cart = request.session.get("cart", {})
    return render(request, "core/home.html", {
        "products": products,
        "cart_count": sum(cart.values()),
    })

def product_page(request, pid):
    product = get_object_or_404(Product, id=pid)
    similar = Product.objects.filter(category=product.category).exclude(id=pid)[:4]
    cart = _get_cart(request)
    return render(request, "core/product_detail.html", {
        "product": product,
        "similar": similar,
        "cart_count": _cart_count(cart),
    })

def cart_page(request):
    items, total_items, subtotal = _cart_receipt_data(request)
    cart = _get_cart(request)
    return render(request, "core/cart.html", {
        "items": items,
        "total_items": total_items,
        "subtotal": subtotal,
        "cart_count": _cart_count(cart),
    })


# ---------- APIs ----------
def all_products(request):
    products = Product.objects.all()
    data = [{
        "id": p.id,
        "name": p.name,
        "price": float(p.price),
        "description": p.description,
        "image": p.image.url if p.image else "",
        "category": str(p.category) if p.category else "",
    } for p in products]
    return JsonResponse(data, safe=False)

def product_detail_api(request, pid):
    product = get_object_or_404(Product, id=pid)
    similar = Product.objects.filter(category=product.category).exclude(id=pid)[:8]
    data = {
        "id": product.id,
        "name": product.name,
        "price": float(product.price),
        "description": product.description,
        "image": product.image.url if product.image else "",
        "similar_products": [{
            "id": s.id,
            "name": s.name,
            "price": float(s.price),
            "image": s.image.url if s.image else ""
        } for s in similar]
    }
    return JsonResponse(data)

def add_to_cart(request, pid):
    product = get_object_or_404(Product, id=pid)
    cart = _get_cart(request)

    key = str(product.id)
    cart[key] = int(cart.get(key, 0)) + 1
    _save_cart(request, cart)

    return JsonResponse({
        "ok": True,
        "message": "Added to cart",
        "cart_count": _cart_count(cart),
        "product_id": product.id,
        "quantity": cart[key],
    })

def set_cart_qty(request, pid, qty):
    get_object_or_404(Product, id=pid)
    cart = _get_cart(request)
    key = str(pid)

    if qty <= 0:
        cart.pop(key, None)
    else:
        cart[key] = int(qty)

    _save_cart(request, cart)
    return JsonResponse({"ok": True, "cart_count": _cart_count(cart)})

def remove_from_cart(request, pid):
    cart = _get_cart(request)
    cart.pop(str(pid), None)
    _save_cart(request, cart)
    return JsonResponse({"ok": True, "cart_count": _cart_count(cart)})

def clear_cart(request):
    _save_cart(request, {})
    return JsonResponse({"ok": True, "cart_count": 0})

def cart_receipt(request):
    items, total_items, subtotal = _cart_receipt_data(request)
    return JsonResponse({
        "items": items,
        "total_items": total_items,
        "subtotal": subtotal,
    })
