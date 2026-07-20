from django.urls import path

from .views import (
    HomePageView,
    ProductCreateView,
    ProductListView,
    ProductDetailView,
    ProductUpdateView,
    ProductDeleteView,
)

urlpatterns = [
    path(" ", HomePageView.as_view(), name="product-home"),
    path("create-product/", ProductCreateView.as_view(), name="create-product"),
    path("list-product/", ProductListView.as_view(), name="list-product"),
    path("detail-product/<int:pk>/", ProductDetailView.as_view(), name="detail-product"),
    path("update-product/<int:pk>/", ProductUpdateView.as_view(), name="update-product"),
    path("delete-product/<int:pk>/", ProductDeleteView.as_view(), name="delete-product"),
]

