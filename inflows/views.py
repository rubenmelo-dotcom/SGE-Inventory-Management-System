from django.views.generic import ListView, CreateView, DetailView
from inflows.models import Inflow
from django.urls import reverse_lazy
from inflows.forms import InflowForm


class InflowListView(ListView):
    model = Inflow
    template_name = 'inflows/inflow_list.html'
    context_object_name = 'inflows'
    paginate_by = 3

    def get_queryset(self):
        queryset = super().get_queryset()
        product = self.request.GET.get('product')

        if product:
            queryset = queryset.filter(
                product__title__icontains=product
            )

        return queryset


class InflowCreateView(CreateView):
    model = Inflow
    template_name = 'inflows/inflow_create.html'
    context_object_name = 'inflow'
    form_class = InflowForm
    success_url = reverse_lazy('inflows:inflow_list')


class InflowDetailView(DetailView):
    model = Inflow
    template_name = 'inflows/inflow_detail.html'
    context_object_name = 'inflow'
