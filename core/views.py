from django.shortcuts import render
from core import metrics
import json
from django.core.serializers.json import DjangoJSONEncoder
from django.contrib.auth.decorators import login_required


@login_required(login_url='login')
def home(request):
    product_metrics = metrics.get_product_metrics()
    sale_metrics = metrics.get_sales_metrics()
    daily_sales_data = metrics.get_daily_sales_data()
    daily_sales_quantity_data = metrics.get_daily_sales_quantity_data()
    get_graphic_product_category_metric = metrics.get_graphic_product_category_metric()
    get_graphic_product_brand_metric = metrics.get_graphic_product_brand_metric()

    context = {
        'product_metrics': product_metrics,
        'sale_metrics': sale_metrics,
        'daily_sales_data': json.dumps(daily_sales_data, cls=DjangoJSONEncoder),
        'daily_sales_quantity_data': json.dumps(daily_sales_quantity_data),
        'product_count_by_category': json.dumps(get_graphic_product_category_metric),
        'product_count_by_brand': json.dumps(get_graphic_product_brand_metric),

    }

    return render(
        request,
        'home.html',
        context
    )
