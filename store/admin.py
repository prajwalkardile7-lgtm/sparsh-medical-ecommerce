from django.contrib import admin
from .models import Category, Product, Order, OrderItem
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {"slug": ("name",)}
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name","category","price","stock","available","prescription_required")
    list_filter = ("category","available","prescription_required")
    search_fields = ("name","description")
    prepopulated_fields = {"slug": ("name",)}
class ItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product","name","price","quantity")
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id","customer_name","phone","total","status","created_at")
    list_editable = ("status",)
    list_filter = ("status",)
    inlines = [ItemInline]
