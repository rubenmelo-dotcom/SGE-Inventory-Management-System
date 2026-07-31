from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from brands.models import Brand
from django.urls import reverse_lazy
from brands.forms import BrandForm


class BrandListView(ListView):
    model = Brand
    template_name = 'brands/brand_list.html'
    context_object_name = 'brands'
    paginate_by = 3

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)
        
        return queryset


class BrandCreateView(CreateView):
    model = Brand
    template_name = 'brands/brand_create.html'
    context_object_name = 'brands'
    form_class = BrandForm
    success_url = reverse_lazy('brands:brand_list')


class BrandDetailView(DetailView):
    model = Brand
    template_name = 'brands/brand_detail.html'
    context_object_name = 'brand'


class BrandUpdateView(UpdateView):
    model = Brand
    template_name = 'brands/brand_update.html'
    context_object_name = 'brand'
    form_class = BrandForm
    success_url = reverse_lazy('brands:brand_list')


class BrandDeleteView(DeleteView):
    model = Brand
    template_name = 'brands/brand_delete.html'
    context_object_name = 'brand'
    success_url = reverse_lazy('brands:brand_list')
