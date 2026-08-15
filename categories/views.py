from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from categories.models import Category
from django.urls import reverse_lazy
from categories.forms import CategoryForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics, status
from categories.serializers import CategorySerializer
from rest_framework.permissions import DjangoModelPermissions
from rest_framework.response import Response


class CategoryListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Category
    template_name = 'categories/category_list.html'
    context_object_name = 'categories'
    paginate_by = 3
    permission_required = 'categories.view_category'

    def get_queryset(self):
        queryset = super().get_queryset()
        name = self.request.GET.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset


class CategoryCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Category
    template_name = 'categories/category_create.html'
    context_object_name = 'category'
    form_class = CategoryForm
    success_url = reverse_lazy('categories:category_list')
    permission_required = 'categories.add_category'


class CategoryDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Category
    template_name = 'categories/category_detail.html'
    context_object_name = 'category'
    permission_required = 'categories.view_category'


class CategoryUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Category
    template_name = 'categories/category_update.html'
    context_object_name = 'category'
    form_class = CategoryForm
    success_url = reverse_lazy('categories:category_list')
    permission_required = 'categories.change_category'


class CategoryDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Category
    template_name = 'categories/category_delete.html'
    context_object_name = 'category'
    success_url = reverse_lazy('categories:category_list')
    permission_required = 'categories.delete_category'


class APICategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = DjangoModelPermissions,


class APICategoryDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = DjangoModelPermissions,

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"message": f"Registro '{instance.name}' deletado com sucesso!"},
            status=status.HTTP_200_OK
        )
