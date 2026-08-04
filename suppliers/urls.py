from django.urls import path
from suppliers import views

app_name = 'suppliers'

urlpatterns = [
    path('list/', views.SupplierListView.as_view(), name='supplier_list'),
    path('create/', views.SupplierCreateView.as_view(), name='supplier_create'),
    path('detail/<int:pk>/', views.SupplierDetailView.as_view(), name='supplier_detail'),
    path('update/<int:pk>/', views.SupplierUpdateView.as_view(), name='supplier_update'),
    path('delete/<int:pk>/', views.SupplierDeleteView.as_view(), name='supplier_delete'),
]
