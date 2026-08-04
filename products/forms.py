from products.models import Product
from django import forms


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = 'title', 'category', 'brand', 'description', 'serie_number',\
                'cost_price', 'selling_price', 'quantity'
        widgets = {
            'title': forms.TextInput(
                {
                    'class': 'form-control',
                    }
            ),
            'category': forms.Select(
                {
                    'class': 'form-control',
                }
            ),
            'brand': forms.Select(
                {
                    'class': 'form-control',
                }
            ),
            'description': forms.Textarea(
                {
                    'class': 'form-control',
                    'rows': 3,
                }
            ),
            'serie_number': forms.TextInput(
                {
                    'class': 'form-control',
                    }
            ),
            'cost_price': forms.NumberInput(
                {
                    'class': 'form-control',
                    }
            ),
            'selling_price': forms.NumberInput(
                {
                    'class': 'form-control',
                    }
            ),
            'quantity': forms.NumberInput(
                {
                    'class': 'form-control',
                    }
            ),
        }
        labels = {
            'title': 'Título',
            'category': 'Categoria',
            'brand': 'Marca',
            'description': 'Descrição',
            'serie_number': 'Número de Série',
            'cost_price': 'Preço de Curso',
            'selling_price': 'Preço Final',
            'quantity': 'Estoque',
        }
