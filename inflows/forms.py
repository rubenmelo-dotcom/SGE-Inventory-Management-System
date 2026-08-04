from inflows.models import Inflow
from django import forms


class InflowForm(forms.ModelForm):
    class Meta:
        model = Inflow
        fields = 'supplier', 'product', 'quantity', 'description',
        widgets = {
            'supplier': forms.Select(
                {
                    'class': 'form-control',
                    'rows': 3,
                }
            ),
            'product': forms.Select(
                {
                    'class': 'form-control',
                    'rows': 3,
                }
            ),
            'quantity': forms.NumberInput(
                {
                    'class': 'form-control',
                    'rows': 3,
                }
            ),
            'description': forms.Textarea(
                {
                    'class': 'form-control',
                    'rows': 3,
                }
            ),
        }
        labels = {
            'supplier': 'Fornecedor',
            'product': 'Produto',
            'quantity': 'Quantidade',
            'description': 'Descrição',
        }
