from django.shortcuts import render, redirect, get_object_or_404

from .models import Product
from .forms import ProductForm

from django.views import View


def home(request):
    return render(request, "index.html")


class ProductListView(View):
    def get(self, request):
        products = Product.objects.all().order_by("-id")
        return render(request, "list_product.html", { "products": products})


class ProductCreateView(View):
    def post(self, request):
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("list-product")

        return render(request, "create_product.html", {"form": form})

    def get(self, request):
        form = ProductForm()
        return render(request, "create_product.html", {"form": form})


class ProductDetailView(View):
    def get(self, request, id):
        product = get_object_or_404(Product, id=id)
        return render(request, "detail_product.html", {"product": product})


class ProductUpdateView(View):
    def get(self, request, id):
        product = get_object_or_404(Product, id=id)
        form = ProductForm(instance = product)
        return render(request, "update_product.html", {"form": form})

    def post(self, request, id):
        product = get_object_or_404(Product, id=id)
        form = ProductForm(request.POST, request.FILES, instance=product)

        if form.is_valid():
            form.save()
            return redirect("list-product")

        return render(request, "update_product.html", {"form": form})


class ProductDeleteView(View):
    def get(self, request, id):
        product = get_object_or_404(Product, id=id)
        return render(request, "delete_product.html", {"product": product })

    def post(self, request, id):
        product = get_object_or_404(Product, id=id)
        product.delete()
        return redirect("list-product")


