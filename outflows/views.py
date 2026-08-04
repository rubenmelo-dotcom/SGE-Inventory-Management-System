from django.views.generic import ListView, CreateView, DetailView
from outflows.models import Outflow
from django.urls import reverse_lazy
from outflows.forms import OutflowForm
from django.db.models import Q


class OutflowListView(ListView):
    model = Outflow
    template_name = 'outflows/outflow_list.html'
    context_object_name = 'outflows'
    paginate_by = 3

    def get_queryset(self):
        queryset = super().get_queryset()
        product = self.request.GET.get('product')

        if product:
            queryset = queryset.filter(
                product__title__icontains=product
            )

        return queryset


class OutflowCreateView(CreateView):
    model = Outflow
    template_name = 'outflows/outflow_create.html'
    context_object_name = 'outflow'
    form_class = OutflowForm
    success_url = reverse_lazy('outflows:outflow_list')


class OutflowDetailView(DetailView):
    model = Outflow
    template_name = 'outflows/outflow_detail.html'
    context_object_name = 'outflow'
