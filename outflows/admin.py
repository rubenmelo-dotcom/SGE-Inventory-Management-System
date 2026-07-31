from django.contrib import admin
from outflows.models import Outflow


@admin.register(Outflow)
class OutflowAdmin(admin.ModelAdmin):
    model = Outflow
    list_display = 'product', 'quantity',
