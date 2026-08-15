from django.urls import path
from brands import views


app_name = 'brands'

urlpatterns = [
    path('list/', views.BrandListView.as_view(), name='brand_list'),
    path('create/', views.BrandCreateView.as_view(), name='brand_create'),
    path('detail/<int:pk>/', views.BrandDetailView.as_view(), name='brand_detail'),
    path('update/<int:pk>/', views.BrandUpdateView.as_view(), name='brand_update'),
    path('delete/<int:pk>/', views.BrandDeleteView.as_view(), name='brand_delete'),
    # API's url's
    path('api/v1/list/', views.APIBrandListCreateView.as_view(), name='api_brand_list'),
    path('api/v1/create/', views.APIBrandListCreateView.as_view(), name='api_brand_create'),
    path('api/v1/detail/<int:pk>/', views.APIBrandDetailUpdateDeleteView.as_view(), name='api_brand_detail'),
    path('api/v1/update/<int:pk>/', views.APIBrandDetailUpdateDeleteView.as_view(), name='api_brand_update'),
    path('api/v1/delete/<int:pk>/', views.APIBrandDetailUpdateDeleteView.as_view(), name='api_brand_delete'),
]
