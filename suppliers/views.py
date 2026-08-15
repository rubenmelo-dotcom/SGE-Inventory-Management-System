from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from suppliers.models import Supplier
from django.urls import reverse_lazy
from suppliers.forms import SupplierForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics, status
from rest_framework.permissions import DjangoModelPermissions
from suppliers.serializers import SupplierSerializer
from rest_framework.response import Response


class SupplierListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Supplier
    template_name = 'suppliers/supplier_list.html'
    context_object_name = 'suppliers'
    paginate_by = 3
    permission_required = 'suppliers.view_supplier'

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset


class SupplierCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Supplier
    template_name = 'suppliers/supplier_create.html'
    context_object_name = 'supplier'
    form_class = SupplierForm
    success_url = reverse_lazy('suppliers:supplier_list')
    permission_required = 'suppliers.add_supplier'


class SupplierDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Supplier
    template_name = 'suppliers/supplier_detail.html'
    context_object_name = 'supplier'
    permission_required = 'suppliers.view_supplier'


class SupplierUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Supplier
    template_name = 'suppliers/supplier_update.html'
    context_object_name = 'supplier'
    form_class = SupplierForm
    success_url = reverse_lazy('suppliers:supplier_list')
    permission_required = 'suppliers.change_supplier'


class SupplierDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Supplier
    template_name = 'suppliers/supplier_delete.html'
    context_object_name = 'supplier'
    success_url = reverse_lazy('suppliers:supplier_list')
    permission_required = 'suppliers.delete_supplier'


class APISupplierListCreateView(generics.ListCreateAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = DjangoModelPermissions,


class APISupplierDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = DjangoModelPermissions,

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"message": f"Registro '{instance.name}' deletado com sucesso!"},
            status=status.HTTP_200_OK
        )
