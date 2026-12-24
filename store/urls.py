from django.urls import path
from . import views
urlpatterns = [
 path("", views.home, name="home"),
 path("product/<slug:slug>/", views.detail, name="detail"),
 path("cart/", views.cart, name="cart"),
 path("cart/add/<int:pk>/", views.add, name="add"),
 path("cart/change/<int:pk>/", views.change, name="change"),
 path("checkout/", views.checkout, name="checkout"),
 path("order/<int:pk>/", views.success, name="success"),
]
