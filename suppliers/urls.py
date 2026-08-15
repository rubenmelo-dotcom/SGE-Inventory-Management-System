from django.urls import path
from suppliers import views

app_name = 'suppliers'

urlpatterns = [
    path('list/', views.SupplierListView.as_view(), name='supplier_list'),
    path('create/', views.SupplierCreateView.as_view(), name='supplier_create'),
    path('detail/<int:pk>/', views.SupplierDetailView.as_view(), name='supplier_detail'),
    path('update/<int:pk>/', views.SupplierUpdateView.as_view(), name='supplier_update'),
    path('delete/<int:pk>/', views.SupplierDeleteView.as_view(), name='supplier_delete'),
    # API's url's
    path('api/v1/list/', views.APISupplierListCreateView.as_view(), name='api_supplier_list'),
    path('api/v1/create/', views.APISupplierListCreateView.as_view(), name='api_supplier_create'),
    path('api/v1/detail/<int:pk>/', views.APISupplierDetailUpdateDeleteView.as_view(), name='api_supplier_detail'),
    path('api/v1/update/<int:pk>/', views.APISupplierDetailUpdateDeleteView.as_view(), name='api_supplier_update'),
    path('api/v1/delete/<int:pk>/', views.APISupplierDetailUpdateDeleteView.as_view(), name='api_supplier_delete'),
]
