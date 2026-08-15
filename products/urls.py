from django.urls import path
from products import views

app_name = 'products'

urlpatterns = [
    path('list/', views.ProductListView.as_view(), name='product_list'),
    path('create/', views.ProductCreateView.as_view(), name='product_create'),
    path('detail/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('update/<int:pk>/', views.ProductUpdateView.as_view(), name='product_update'),
    path('delete/<int:pk>/', views.ProductDeleteView.as_view(), name='product_delete'),
    # API's url's
    path('api/v1/list/', views.APIProductListCreateView.as_view(), name='api_product_list'),
    path('api/v1/create/', views.APIProductListCreateView.as_view(), name='api_product_create'),
    path('api/v1/detail/<int:pk>/', views.APIProductDetailUpdateDeleteView.as_view(), name='api_product_detail'),
    path('api/v1/update/<int:pk>/', views.APIProductDetailUpdateDeleteView.as_view(), name='api_oproduct_update'),
    path('api/v1/delete/<int:pk>/', views.APIProductDetailUpdateDeleteView.as_view(), name='api_product_delete'),

]
