from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from products.models import Product
from django.urls import reverse_lazy
from products.forms import ProductForm
from django.db.models import Q


class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    paginate_by = 3

    def get_queryset(self):
        queryset = super().get_queryset()
        title = self.request.GET.get('title')

        if title:
            queryset = queryset.filter(
                Q(title__icontains=title) |
                Q(category__name__icontains=title) |
                Q(brand__name__icontains=title)
            )

        return queryset


class ProductCreateView(CreateView):
    model = Product
    template_name = 'products/product_create.html'
    context_object_name = 'product'
    form_class = ProductForm
    success_url = reverse_lazy('products:product_list')


class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'


class ProductUpdateView(UpdateView):
    model = Product
    template_name = 'products/product_update.html'
    context_object_name = 'product'
    form_class = ProductForm
    success_url = reverse_lazy('products:product_list')


class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'products/product_delete.html'
    context_object_name = 'product'
    success_url = reverse_lazy('products:product_list')
