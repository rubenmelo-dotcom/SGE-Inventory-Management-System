from django.urls import path
from outflows import views

app_name = 'outflows'

urlpatterns = [
    path('list/', views.OutflowListView.as_view(), name='outflow_list'),
    path('create/', views.OutflowCreateView.as_view(), name='outflow_create'),
    path('detail/<int:pk>/', views.OutflowDetailView.as_view(), name='outflow_detail'),
    # API's url's
    path('api/v1/list/', views.APIOutflowListCreateView.as_view(), name='api_outflow_list'),
    path('api/v1/create/', views.APIOutflowListCreateView.as_view(), name='api_outflow_create'),
    path('api/v1/detail/<int:pk>/', views.APIOutflowDetailUpdateDeleteView.as_view(), name='api_outflow_detail'),
    path('api/v1/update/<int:pk>/', views.APIOutflowDetailUpdateDeleteView.as_view(), name='api_outflow_update'),
    path('api/v1/delete/<int:pk>/', views.APIOutflowDetailUpdateDeleteView.as_view(), name='api_outflow_delete'),
]
