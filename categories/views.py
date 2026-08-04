from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from categories.models import Category
from django.urls import reverse_lazy
from categories.forms import CategoryForm


class CategoryListView(ListView):
    model = Category
    template_name = 'categories/category_list.html'
    context_object_name = 'categories'
    paginate_by = 3

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)
        
        return queryset


class CategoryCreateView(CreateView):
    model = Category
    template_name = 'categories/category_create.html'
    context_object_name = 'category'
    form_class = CategoryForm
    success_url = reverse_lazy('categories:category_list')


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'categories/category_detail.html'
    context_object_name = 'category'


class CategoryUpdateView(UpdateView):
    model = Category
    template_name = 'categories/category_update.html'
    context_object_name = 'category'
    form_class = CategoryForm
    success_url = reverse_lazy('categories:category_list')


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'categories/category_delete.html'
    context_object_name = 'category'
    success_url = reverse_lazy('categories:category_list')
