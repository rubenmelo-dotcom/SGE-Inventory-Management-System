from django.urls import path
from inflows import views

app_name = 'inflows'

urlpatterns = [
    path('list/', views.InflowListView.as_view(), name='inflow_list'),
    path('create/', views.InflowCreateView.as_view(), name='inflow_create'),
    path('detail/<int:pk>/', views.InflowDetailView.as_view(), name='inflow_detail'),
    # API's url's
    path('api/v1/list/', views.APIInflowListCreateView.as_view(), name='api_inflow_list'),
    path('api/v1/create/', views.APIInflowListCreateView.as_view(), name='api_inflow_create'),
    path('api/v1/detail/<int:pk>/', views.APIInflowDetailUpdateDeleteView.as_view(), name='api_inflow_detail'),
    path('api/v1/update/<int:pk>/', views.APIInflowDetailUpdateDeleteView.as_view(), name='api_inflow_update'),
    path('api/v1/delete/<int:pk>/', views.APIInflowDetailUpdateDeleteView.as_view(), name='api_inflow_delete'),
]
