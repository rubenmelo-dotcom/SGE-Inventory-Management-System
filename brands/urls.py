from django.contrib import admin
from django.urls import path, include
from brands import views

app_name = 'brands'

urlpatterns = [
    path('list/', views.BrandListView.as_view(), name='brand_list'),
    path('create/', views.BrandCreateView.as_view(), name='brand_create'),
    path('detail/<int:pk>/', views.BrandDetailView.as_view(), name='brand_detail'),
    path('update/<int:pk>/', views.BrandUpdateView.as_view(), name='brand_update'),
    path('delete/<int:pk>/', views.BrandDeleteView.as_view(), name='brand_delete'),
]
