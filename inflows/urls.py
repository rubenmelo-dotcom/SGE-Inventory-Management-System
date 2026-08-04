from django.contrib import admin
from django.urls import path, include
from inflows import views

app_name = 'inflows'

urlpatterns = [
    path('list/', views.InflowListView.as_view(), name='inflow_list'),
    path('create/', views.InflowCreateView.as_view(), name='inflow_create'),
    path('detail/<int:pk>/', views.InflowDetailView.as_view(), name='inflow_detail'),
]
