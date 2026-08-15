from django.urls import path
from categories import views

app_name = 'categories'

urlpatterns = [
    path('list/', views.CategoryListView.as_view(), name='category_list'),
    path('create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('detail/<int:pk>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('update/<int:pk>/', views.CategoryUpdateView.as_view(), name='category_update'),
    path('delete/<int:pk>/', views.CategoryDeleteView.as_view(), name='category_delete'),
    # API's url's
    path('api/v1/list/', views.APICategoryListCreateView.as_view(), name='api_category_list'),
    path('api/v1/create/', views.APICategoryListCreateView.as_view(), name='api_category_create'),
    path('api/v1/detail/<int:pk>/', views.APICategoryDetailUpdateDeleteView.as_view(), name='api_category_detail'),
    path('api/v1/update/<int:pk>/', views.APICategoryDetailUpdateDeleteView.as_view(), name='api_category_update'),
    path('api/v1/delete/<int:pk>/', views.APICategoryDetailUpdateDeleteView.as_view(), name='api_category_delete'),
]
