from django.contrib import admin
from django.urls import path, include
from categories import views

app_name = 'categories'

urlpatterns = [
    path('list/', views.CategoryListView.as_view(), name='category_list'),
    path('create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('detail/<int:pk>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('update/<int:pk>/', views.CategoryUpdateView.as_view(), name='category_update'),
    path('delete/<int:pk>/', views.CategoryDeleteView.as_view(), name='category_delete'),
]
