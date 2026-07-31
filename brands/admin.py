from atexit import register
from django.contrib import admin
from brands.models import Brand


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    model = Brand
    list_display = 'id', 'name', 'created_at', 'updated_at',
