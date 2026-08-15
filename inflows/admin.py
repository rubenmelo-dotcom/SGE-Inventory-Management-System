from django.contrib import admin
from inflows.models import Inflow


@admin.register(Inflow)
class InflowAdmin(admin.ModelAdmin):
    model = Inflow
    list_display = 'supplier', 'product', 'quantity'
