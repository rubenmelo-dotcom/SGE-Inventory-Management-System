from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from suppliers.models import Supplier
from django.urls import reverse_lazy
from suppliers.forms import SupplierForm


class SupplierListView(ListView):
    model = Supplier
    template_name = 'suppliers/supplier_list.html'
    context_object_name = 'suppliers'
    paginate_by = 3

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)
        
        return queryset


class SupplierCreateView(CreateView):
    model = Supplier
    template_name = 'suppliers/supplier_create.html'
    context_object_name = 'supplier'
    form_class = SupplierForm
    success_url = reverse_lazy('suppliers:supplier_list')


class SupplierDetailView(DetailView):
    model = Supplier
    template_name = 'suppliers/supplier_detail.html'
    context_object_name = 'supplier'


class SupplierUpdateView(UpdateView):
    model = Supplier
    template_name = 'suppliers/supplier_update.html'
    context_object_name = 'supplier'
    form_class = SupplierForm
    success_url = reverse_lazy('suppliers:supplier_list')


class SupplierDeleteView(DeleteView):
    model = Supplier
    template_name = 'suppliers/supplier_delete.html'
    context_object_name = 'supplier'
    success_url = reverse_lazy('suppliers:supplier_list')
