from rest_framework import serializers
from outflows.models import Outflow


class OutflowSerializer(serializers.ModelSerializer):
    product_title = serializers.ReadOnlyField(source='product.title')

    class Meta:
        model = Outflow
        fields = ('id',
                  'product',
                  'product_title',
                  'quantity',
                  'description',
                  'created_at',
                  'updated_at',)
        extra_kwargs = {
            'product': {'write_only': True},
        }
        read_only_fields = 'id', 'created_at',
