from decimal import Decimal
from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category, Order, OrderItem

def home(request):
    qs = Product.objects.filter(available=True, stock__gt=0).select_related("category")
    q = request.GET.get("q","").strip()
    if q: qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q) | Q(category__name__icontains=q))
    return render(request,"store/home.html",{"products":qs,"categories":Category.objects.all(),"query":q})

def detail(request, slug):
    return render(request,"store/detail.html",{"product":get_object_or_404(Product,slug=slug,available=True)})

def add(request, pk):
    if request.method == "POST":
        p = get_object_or_404(Product,pk=pk,available=True)
        c = request.session.get("cart",{})
        c[str(pk)] = min(int(c.get(str(pk),0))+1,p.stock)
        request.session["cart"] = c
        messages.success(request, f"{p.name} added to your cart.")
    return redirect(request.META.get("HTTP_REFERER","home"))

def cart(request):
    rows, total = [], Decimal("0")
    for pid, qty in request.session.get("cart",{}).items():
        p = Product.objects.filter(pk=pid,available=True).first()
        if p:
            qty = min(int(qty),p.stock)
            sub = p.price*qty
            rows.append((p,qty,sub)); total += sub
    return render(request,"store/cart.html",{"rows":rows,"total":total})

def change(request, pk):
    if request.method == "POST":
        p = get_object_or_404(Product,pk=pk)
        qty = int(request.POST.get("quantity",0))
        c = request.session.get("cart",{})
        if qty <= 0: c.pop(str(pk),None)
        else: c[str(pk)] = min(qty,p.stock)
        request.session["cart"] = c
    return redirect("cart")

@transaction.atomic
def checkout(request):
    cartdata = request.session.get("cart",{})
    products, total, needs_rx = [], Decimal("0"), False
    for pid, qty in cartdata.items():
        p = Product.objects.select_for_update().filter(pk=pid,available=True).first()
        if not p or p.stock < int(qty):
            messages.error(request,"A cart item is unavailable or stock has changed.")
            return redirect("cart")
        products.append((p,int(qty))); total += p.price*int(qty)
        needs_rx = needs_rx or p.prescription_required
    if not products: return redirect("cart")
    if request.method == "POST":
        name, phone, address = [request.POST.get(k,"").strip() for k in ("name","phone","address")]
        rx = request.FILES.get("prescription")
        if not name or not phone or not address:
            messages.error(request,"Please complete all required details.")
        elif needs_rx and not rx:
            messages.error(request,"Upload a prescription for prescription-required items.")
        else:
            order = Order.objects.create(customer_name=name,phone=phone,address=address,prescription=rx,total=total,status="Pending review" if needs_rx else "Confirmed")
            for p, qty in products:
                OrderItem.objects.create(order=order,product=p,name=p.name,price=p.price,quantity=qty)
                p.stock -= qty; p.save(update_fields=["stock"])
            request.session["cart"] = {}
            return redirect("success",pk=order.pk)
    return render(request,"store/checkout.html",{"products":products,"total":total,"needs_rx":needs_rx})

def success(request, pk):
    return render(request,"store/success.html",{"order":get_object_or_404(Order,pk=pk)})
