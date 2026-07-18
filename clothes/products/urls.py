from django.urls import path

from .views import (
    home,
    ProductCreateView,
    ProductListView,
    ProductDetailView,
    ProductUpdateView,
    ProductDeleteView,
)

urlpatterns = [
    path("product-home/", home, name="product-home"),
    path("create-product/", ProductCreateView.as_view(), name="create-product"),
    path("list-product/", ProductListView.as_view(), name="list-product"),
    path("detail-product/<int:id>/", ProductDetailView.as_view(), name="detail-product"),
    path("update-product/<int:id>/", ProductUpdateView.as_view(), name="update-product"),
    path("delete-product/<int:id>/", ProductDeleteView.as_view(), name="delete-product"),
]

