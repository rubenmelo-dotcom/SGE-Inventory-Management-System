from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from brands.models import Brand
from django.urls import reverse_lazy
from brands.forms import BrandForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from brands.serializers import BrandSerializer
from rest_framework import generics, status
from rest_framework.permissions import DjangoModelPermissions
from rest_framework.response import Response


class BrandListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Brand
    template_name = 'brands/brand_list.html'
    context_object_name = 'brands'
    paginate_by = 3
    permission_required = 'brands.view_brand'

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset


class BrandCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Brand
    template_name = 'brands/brand_create.html'
    context_object_name = 'brand'
    form_class = BrandForm
    success_url = reverse_lazy('brands:brand_list')
    permission_required = 'brands.add_brand'


class BrandDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Brand
    template_name = 'brands/brand_detail.html'
    context_object_name = 'brand'
    permission_required = 'brands.view_brand'


class BrandUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Brand
    template_name = 'brands/brand_update.html'
    context_object_name = 'brand'
    form_class = BrandForm
    success_url = reverse_lazy('brands:brand_list')
    permission_required = 'brands.change_brand'


class BrandDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Brand
    template_name = 'brands/brand_delete.html'
    context_object_name = 'brand'
    success_url = reverse_lazy('brands:brand_list')
    permission_required = 'brands.delete_brand'


class APIBrandListCreateView(generics.ListCreateAPIView):
    queryset = Brand.objects.all().order_by('-id')
    serializer_class = BrandSerializer
    permission_classes = DjangoModelPermissions,


class APIBrandDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_classes = DjangoModelPermissions,

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"message": f"Registro '{instance.name}' deletado com sucesso!"},
            status=status.HTTP_200_OK
        )
