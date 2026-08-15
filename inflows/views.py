from django.views.generic import ListView, CreateView, DetailView
from inflows.models import Inflow
from django.urls import reverse_lazy
from inflows.forms import InflowForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework.permissions import DjangoModelPermissions
from inflows.serializers import InflowSerializer
from rest_framework import generics


class InflowListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Inflow
    template_name = 'inflows/inflow_list.html'
    context_object_name = 'inflows'
    paginate_by = 3
    permission_required = 'inflows.view_inflow'

    def get_queryset(self):
        queryset = super().get_queryset()
        product = self.request.GET.get('product')

        if product:
            queryset = queryset.filter(
                product__title__icontains=product
            )

        return queryset


class InflowCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Inflow
    template_name = 'inflows/inflow_create.html'
    context_object_name = 'inflow'
    form_class = InflowForm
    success_url = reverse_lazy('inflows:inflow_list')
    permission_required = 'inflows.add_inflow'


class InflowDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Inflow
    template_name = 'inflows/inflow_detail.html'
    context_object_name = 'inflow'
    permission_required = 'inflows.view_inflow'


class APIInflowListCreateView(generics.ListCreateAPIView):
    queryset = Inflow.objects.all()
    serializer_class = InflowSerializer
    permission_classes = DjangoModelPermissions,


class APIInflowDetailUpdateDeleteView(generics.RetrieveAPIView):
    queryset = Inflow.objects.all()
    serializer_class = InflowSerializer
    permission_classes = DjangoModelPermissions,
