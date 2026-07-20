from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "name",
            "brand",
            "category",
            "color",
            "price",
            "stock",
            "status",
            "image",
            "description",
            'model',
            'warranty'
        ]

    def clean_name(self):
        name = self.cleaned_data["name"]

        if len(name) < 3:
            raise forms.ValidationError(
                "Product name must contain at least 3 characters."
            )
        return name


    def clean_price(self):
        price = self.cleaned_data["price"]

        if price <= 0:
            raise forms.ValidationError(
                "Price must be greater than 0."
            )
        return price


