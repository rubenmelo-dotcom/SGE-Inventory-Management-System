from suppliers.models import Supplier
from django import forms


class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = 'name', 'description',
        widgets = {
            'name': forms.TextInput(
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
        }
        labels = {
            'name': 'Nome',
            'description': 'Descrição',
        }
