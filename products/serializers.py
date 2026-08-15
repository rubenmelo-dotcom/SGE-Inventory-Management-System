from rest_framework import serializers
from products.models import Product


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.ReadOnlyField(source='category.name')
    brand_name = serializers.ReadOnlyField(source='brand.name')

    class Meta:
        model = Product
        fields = (
            'id',
            'title',
            'quantity',
            'category',
            'category_name',
            'brand',
            'brand_name',
            'description',
            'serie_number',
            'cost_price',
            'selling_price',)
        extra_kwargs = {
            'category': {'write_only': True},
            'brand': {'write_only': True},
        }
        read_only_fields = 'id', 'created_at', 'created_at', 'updated_at',
