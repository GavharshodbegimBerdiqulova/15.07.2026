from django.contrib import admin
from .models import Category, Brand, Product, Order


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name"]

    search_fields = [
        "name",
    ]


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "country",
    ]

    search_fields = [
        "name",
        "country",
    ]


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "brand",
        "category",
        "gender",
        "color",
        "price",
        "stock",
        "status",
    ]

    list_filter = [
        "category",
        "brand",
        "gender",
        "status",
    ]

    search_fields = [
        "name",
        "brand__name",
        "category__name",
    ]

    ordering = ["name"]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        "user",
        "product",
        "quantity",
        "total_price",
        "order_date",
    ]

    list_filter = [
        "order_date",
    ]

    search_fields = [
        "user__username",
        "product__name",
    ]

    ordering = ["-order_date"]