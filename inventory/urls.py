from django.urls import path
from . import views

urlpatterns = [
    path("status/", views.test_views, name="inventory_status"),
    path("products/", views.product_list, name='product_list'),
    path("count/", views.stock_count_create, name='stock_count_create'),
    path("stock/", views.stock_overview, name='stock_overview'),
]