from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("product/<int:pid>/", views.product_page, name="product_page"),
    path("cart/", views.cart_page, name="cart_page"),

    # APIs
    path("api/cart/add/<int:pid>/", views.add_to_cart, name="add_to_cart"),
    path("api/cart/receipt/", views.cart_receipt, name="cart_receipt"),
    path("api/cart/remove/<int:pid>/", views.remove_from_cart, name="remove_from_cart"),
    path("api/cart/set/<int:pid>/<int:qty>/", views.set_cart_qty, name="set_cart_qty"),
    path("api/cart/clear/", views.clear_cart, name="clear_cart"),
]
