from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from products.models import Product
from django.urls import reverse_lazy
from products.forms import ProductForm
from django.db.models import Q
from brands.models import Brand
from categories.models import Category
from core.metrics import get_product_metrics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics, status
from rest_framework.permissions import DjangoModelPermissions
from products.serializers import ProductSerializer
from rest_framework.response import Response


class ProductListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    paginate_by = 3
    permission_required = 'products.view_product'

    def get_queryset(self):
        queryset = super().get_queryset()
        title = self.request.GET.get('title')
        category = self.request.GET.get('category')
        brand = self.request.GET.get('brand')
        serie_number = self.request.GET.get('serie_number')

        if title:
            queryset = queryset.filter(
                Q(title__icontains=title) |  # noqa: W504
                Q(category__name__icontains=title) |  # noqa: W504
                Q(brand__name__icontains=title)
            )

        if category:
            queryset = queryset.filter(category__pk=category)

        if brand:
            queryset = queryset.filter(brand__pk=brand)

        if serie_number:
            queryset = queryset.filter(serie_number__icontains=serie_number)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['brands'] = Brand.objects.all()
        context['categories'] = Category.objects.all()
        context['product_metrics'] = get_product_metrics
        return context


class ProductCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Product
    template_name = 'products/product_create.html'
    context_object_name = 'product'
    form_class = ProductForm
    success_url = reverse_lazy('products:product_list')
    permission_required = 'products.add_product'


class ProductDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'
    permission_required = 'products.view_product'


class ProductUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Product
    template_name = 'products/product_update.html'
    context_object_name = 'product'
    form_class = ProductForm
    success_url = reverse_lazy('products:product_list')
    permission_required = 'products.change_product'


class ProductDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Product
    template_name = 'products/product_delete.html'
    context_object_name = 'product'
    success_url = reverse_lazy('products:product_list')
    permission_required = 'products.delete_product'


class APIProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = DjangoModelPermissions,


class APIProductDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = DjangoModelPermissions,

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"message": f"Registro '{instance.name}' deletado com sucesso!"},
            status=status.HTTP_200_OK
        )
