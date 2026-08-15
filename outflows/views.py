from django.views.generic import ListView, CreateView, DetailView
from outflows.models import Outflow
from django.urls import reverse_lazy
from outflows.forms import OutflowForm
from core.metrics import get_sales_metrics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework.permissions import DjangoModelPermissions
from outflows.serializers import OutflowSerializer
from rest_framework import generics


class OutflowListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Outflow
    template_name = 'outflows/outflow_list.html'
    context_object_name = 'outflows'
    paginate_by = 3
    permission_required = 'outflows.view_outflow'

    def get_queryset(self):
        queryset = super().get_queryset()
        product = self.request.GET.get('product')

        if product:
            queryset = queryset.filter(
                product__title__icontains=product
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sale_metrics'] = get_sales_metrics()
        return context


class OutflowCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Outflow
    template_name = 'outflows/outflow_create.html'
    context_object_name = 'outflow'
    form_class = OutflowForm
    success_url = reverse_lazy('outflows:outflow_list')
    permission_required = 'outflows.add_outflow'


class OutflowDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Outflow
    template_name = 'outflows/outflow_detail.html'
    context_object_name = 'outflow'
    permission_required = 'outflows.view_outflow'


class APIOutflowListCreateView(generics.ListCreateAPIView):
    queryset = Outflow.objects.all()
    serializer_class = OutflowSerializer
    permission_classes = DjangoModelPermissions,


class APIOutflowDetailUpdateDeleteView(generics.RetrieveAPIView):
    queryset = Outflow.objects.all()
    serializer_class = OutflowSerializer
    permission_classes = DjangoModelPermissions,
