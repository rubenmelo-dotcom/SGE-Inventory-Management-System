from rest_framework import serializers
from inflows.models import Inflow


class InflowSerializer(serializers.ModelSerializer):
    supplier_name = serializers.ReadOnlyField(source='supplier.name')
    product_title = serializers.ReadOnlyField(source='product.title')

    class Meta:
        model = Inflow
        fields = ('id',
                  'supplier',
                  'supplier_name',
                  'product',
                  'product_title',
                  'quantity',
                  'description',
                  'created_at',
                  'updated_at',)
        extra_kwargs = {
            'supplier': {'write_only': True},
            'product': {'write_only': True},
        }
        read_only_fields = 'id', 'created_at',
