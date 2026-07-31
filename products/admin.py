from django.contrib import admin
from products.models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    model = Product
    list_display = 'id', 'title', 'category', 'brand', 'quantity',
    ordering = 'title',
