from django.urls import path
from outflows import views

app_name = 'outflows'

urlpatterns = [
    path('list/', views.OutflowListView.as_view(), name='outflow_list'),
    path('create/', views.OutflowCreateView.as_view(), name='outflow_create'),
    path('detail/<int:pk>/', views.OutflowDetailView.as_view(), name='outflow_detail'),
]
