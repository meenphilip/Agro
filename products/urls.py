"""URL configuration for the products app."""

from django.urls import path

from . import views

app_name = "products"

urlpatterns = [
    path("", views.HomePageView.as_view(), name="home"),
    path(
        "category/<slug:slug>/",
        views.ProductListByCategoryView.as_view(),
        name="product_list_by_category",
    ),
]
