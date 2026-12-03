from django.urls import path
from . import views

urlpatterns = [
    path("status/", views.test_views, name="inventory_status"),
]