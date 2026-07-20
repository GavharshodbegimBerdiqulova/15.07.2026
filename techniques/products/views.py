from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from .models import Product
from .forms import ProductForm

from django.views.generic import (
    TemplateView,
    ListView,
    CreateView,
    DetailView,
    UpdateView,
    DeleteView,
)


class HomePageView(TemplateView):
    template_name = "index.html"

# def home(request):
#     return render(request, "index.html")


class ProductListView(ListView):
    queryset = Product.objects.all().order_by("-id")
    template_name = "list_product.html"
    context_object_name = "products"

# class ProductListView(View):
#     def get(self, request):
#         products = Product.objects.all().order_by("-id")
#         return render(request, "list_product.html", { "products": products})


class ProductCreateView(CreateView):
    model = Product
    fields = [
        "name",
        "brand",
        "category",
        "model",
        "color",
        "price",
        "stock",
        "status",
        "image",
        "description",
        "warranty",
    ]
    template_name = "create_product.html"
    success_url = reverse_lazy("list-product")

# class ProductCreateView(View):
#     def get(self, request):
#         form = ProductForm()
#         return render(request, "create_product.html", {"form": form})

#     def post(self, request):
#         form = ProductForm(request.POST, request.FILES)

#         if form.is_valid():
#             form.save()
#             return redirect("list-product")

#         return render(request, "create_product.html", {"form": form})


class ProductDetailView(DetailView):
    model = Product
    template_name = "detail_product.html"
    context_object_name = "product"

# class ProductDetailView(View):
#     def get(self, request, id):
#         product = get_object_or_404(Product, id=id)
#         return render(request, "detail_product.html", {"product": product})


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "update_product.html"
    success_url = reverse_lazy("list-product")

# class ProductUpdateView(View):
#     def get(self, request, id):
#         product = get_object_or_404(Product, id=id)
#         form = ProductForm(instance = product)
#         return render(request, "update_product.html", {"form": form})

#     def post(self, request, id):
#         product = get_object_or_404(Product, id=id)
#         form = ProductForm(request.POST, request.FILES, instance=product)

#         if form.is_valid():
#             form.save()
#             return redirect("list-product")

#         return render(request, "update_product.html", {"form": form})


class ProductDeleteView(DeleteView):
    model = Product
    template_name = "delete_product.html"
    context_object_name = "product"
    success_url = reverse_lazy("list-product")

# class ProductDeleteView(View):
#     def get(self, request, id):
#         product = get_object_or_404(Product, id=id)
#         return render(request, "delete_product.html", {"product": product })

#     def post(self, request, id):
#         product = get_object_or_404(Product, id=id)
#         product.delete()
#         return redirect("list-product")


